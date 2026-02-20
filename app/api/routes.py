"""
API Routes for the Aftercare Agent
"""

from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import joinedload
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

from models.database import (
    get_db, Practitioner, Procedure, SequenceMessage,
    Client, ClientJourney, SentMessage
)
from services.sms import send_panic_alert

router = APIRouter()


# === Pydantic Schemas ===

class StartJourneyRequest(BaseModel):
    client_name: str
    client_phone: str
    procedure_id: int
    client_email: Optional[str] = None


class ProcedureCreate(BaseModel):
    name: str
    description: Optional[str] = None


class MessageCreate(BaseModel):
    delay_hours: float
    message_text: str
    include_panic_button: bool = False
    order: int = 0


class ConcernReport(BaseModel):
    journey_id: int
    note: Optional[str] = None


# === Dashboard Endpoints ===

@router.get("/dashboard")
async def get_dashboard(db: AsyncSession = Depends(get_db)):
    """Get overview stats for the dashboard"""
    # For MVP, use practitioner_id = 1 (single-tenant)
    
    # Active journeys
    active_result = await db.execute(
        select(ClientJourney)
        .options(joinedload(ClientJourney.client), joinedload(ClientJourney.procedure))
        .where(ClientJourney.completed == False, ClientJourney.paused == False)
    )
    active_journeys = active_result.unique().scalars().all()
    
    # Completed journeys
    completed_result = await db.execute(
        select(ClientJourney).where(ClientJourney.completed == True)
    )
    completed = completed_result.scalars().all()
    
    # Flagged concerns
    flagged_result = await db.execute(
        select(ClientJourney)
        .options(joinedload(ClientJourney.client), joinedload(ClientJourney.procedure))
        .where(ClientJourney.concern_flagged == True)
    )
    flagged = flagged_result.unique().scalars().all()
    
    # Total messages sent
    msg_result = await db.execute(select(SentMessage))
    messages = msg_result.scalars().all()
    
    return {
        "stats": {
            "active_journeys": len(active_journeys),
            "completed_journeys": len(completed),
            "flagged_concerns": len([f for f in flagged if not f.completed]),
            "total_messages_sent": len(messages)
        },
        "active_journeys": [
            {
                "id": j.id,
                "client_name": j.client.name,
                "client_phone": j.client.phone,
                "procedure": j.procedure.name,
                "started_at": j.started_at.isoformat(),
                "concern_flagged": j.concern_flagged
            }
            for j in active_journeys
        ],
        "flagged_concerns": [
            {
                "id": j.id,
                "client_name": j.client.name,
                "client_phone": j.client.phone,
                "procedure": j.procedure.name,
                "concern_note": j.concern_note,
                "started_at": j.started_at.isoformat()
            }
            for j in flagged if not j.completed
        ]
    }


# === Journey Management ===

@router.post("/journeys/start")
async def start_journey(request: StartJourneyRequest, db: AsyncSession = Depends(get_db)):
    """Start a new aftercare journey for a client"""
    
    # Verify procedure exists
    procedure = await db.get(Procedure, request.procedure_id)
    if not procedure:
        raise HTTPException(status_code=404, detail="Procedure not found")
    
    # Find or create client
    result = await db.execute(
        select(Client).where(
            Client.phone == request.client_phone,
            Client.practitioner_id == procedure.practitioner_id
        )
    )
    client = result.scalar_one_or_none()
    
    if not client:
        client = Client(
            practitioner_id=procedure.practitioner_id,
            name=request.client_name,
            phone=request.client_phone,
            email=request.client_email
        )
        db.add(client)
        await db.flush()
    else:
        # Update name if changed
        client.name = request.client_name
    
    # Create the journey
    journey = ClientJourney(
        client_id=client.id,
        procedure_id=procedure.id
    )
    db.add(journey)
    await db.commit()
    await db.refresh(journey)
    
    return {
        "success": True,
        "journey_id": journey.id,
        "message": f"Aftercare journey started for {client.name} ({procedure.name})"
    }


@router.get("/journeys")
async def list_journeys(
    active_only: bool = True,
    db: AsyncSession = Depends(get_db)
):
    """List all journeys"""
    query = select(ClientJourney).options(
        joinedload(ClientJourney.client),
        joinedload(ClientJourney.procedure),
        joinedload(ClientJourney.sent_messages)
    )
    
    if active_only:
        query = query.where(ClientJourney.completed == False)
    
    result = await db.execute(query)
    journeys = result.unique().scalars().all()
    
    return [
        {
            "id": j.id,
            "client_name": j.client.name,
            "client_phone": j.client.phone,
            "procedure": j.procedure.name,
            "started_at": j.started_at.isoformat(),
            "completed": j.completed,
            "paused": j.paused,
            "concern_flagged": j.concern_flagged,
            "messages_sent": len(j.sent_messages)
        }
        for j in journeys
    ]


@router.post("/journeys/{journey_id}/pause")
async def pause_journey(journey_id: int, db: AsyncSession = Depends(get_db)):
    """Pause an active journey"""
    journey = await db.get(ClientJourney, journey_id)
    if not journey:
        raise HTTPException(status_code=404, detail="Journey not found")
    journey.paused = True
    await db.commit()
    return {"success": True, "message": "Journey paused"}


@router.post("/journeys/{journey_id}/resume")
async def resume_journey(journey_id: int, db: AsyncSession = Depends(get_db)):
    """Resume a paused journey"""
    journey = await db.get(ClientJourney, journey_id)
    if not journey:
        raise HTTPException(status_code=404, detail="Journey not found")
    journey.paused = False
    await db.commit()
    return {"success": True, "message": "Journey resumed"}


# === Procedure Management ===

@router.get("/procedures")
async def list_procedures(db: AsyncSession = Depends(get_db)):
    """List all procedures with their message sequences"""
    result = await db.execute(
        select(Procedure)
        .options(joinedload(Procedure.messages))
    )
    procedures = result.unique().scalars().all()
    
    return [
        {
            "id": p.id,
            "name": p.name,
            "description": p.description,
            "message_count": len(p.messages),
            "messages": [
                {
                    "id": m.id,
                    "delay_hours": m.delay_hours,
                    "message_text": m.message_text,
                    "include_panic_button": m.include_panic_button,
                    "enabled": m.enabled
                }
                for m in sorted(p.messages, key=lambda x: x.delay_hours)
            ]
        }
        for p in procedures
    ]


# === Webhook for Incoming SMS (Twilio) ===

@router.post("/webhook/sms")
async def handle_incoming_sms(request: Request, db: AsyncSession = Depends(get_db)):
    """
    Handle incoming SMS from clients (e.g., HELP replies).
    This endpoint is called by Twilio when a client texts back.
    """
    form_data = await request.form()
    from_number = form_data.get("From", "")
    body = form_data.get("Body", "").strip().upper()
    
    if body in ["HELP", "SOS", "CONCERN", "WORRIED", "PROBLEM"]:
        # Find the active journey for this phone number
        result = await db.execute(
            select(ClientJourney)
            .options(
                joinedload(ClientJourney.client),
                joinedload(ClientJourney.procedure)
                    .joinedload(Procedure.practitioner)
            )
            .join(Client)
            .where(
                Client.phone == from_number,
                ClientJourney.completed == False
            )
            .order_by(ClientJourney.started_at.desc())
        )
        journey = result.unique().scalars().first()
        
        if journey:
            journey.concern_flagged = True
            journey.concern_note = f"Client replied: {form_data.get('Body', '')}"
            await db.commit()
            
            # Alert the practitioner
            if journey.procedure.practitioner.phone:
                await send_panic_alert(
                    practitioner_phone=journey.procedure.practitioner.phone,
                    client_name=journey.client.name,
                    client_phone=journey.client.phone,
                    procedure=journey.procedure.name
                )
            
            # Respond to client
            from twilio.twiml.messaging_response import MessagingResponse
            resp = MessagingResponse()
            resp.message(
                f"We've notified your provider about your concern. "
                f"They will reach out to you shortly. "
                f"If this is a medical emergency, please call 911."
            )
            return str(resp)
    
    # Default response for any other message
    from twilio.twiml.messaging_response import MessagingResponse
    resp = MessagingResponse()
    resp.message("Thanks for your message! If you have a concern about your procedure, reply HELP.")
    return str(resp)
