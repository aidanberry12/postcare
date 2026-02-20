"""
Message scheduler — checks for due messages and sends them.
Runs on a background loop via APScheduler.
"""

import logging
from datetime import datetime, timedelta
from sqlalchemy import select
from sqlalchemy.orm import joinedload
from models.database import async_session, ClientJourney, SequenceMessage, SentMessage, Client, Procedure
from services.sms import send_sms

logger = logging.getLogger(__name__)


async def check_and_send_due_messages():
    """
    Check all active journeys for messages that are due to be sent.
    Called periodically by the scheduler.
    """
    async with async_session() as session:
        # Get all active (non-completed, non-paused) journeys
        result = await session.execute(
            select(ClientJourney)
            .options(
                joinedload(ClientJourney.client),
                joinedload(ClientJourney.procedure).joinedload(Procedure.messages),
                joinedload(ClientJourney.sent_messages)
            )
            .where(
                ClientJourney.completed == False,
                ClientJourney.paused == False
            )
        )
        journeys = result.unique().scalars().all()
        
        now = datetime.utcnow()
        messages_sent = 0
        
        for journey in journeys:
            # Get IDs of already-sent message texts to avoid duplicates
            sent_texts = {sm.message_text for sm in journey.sent_messages}
            
            for seq_msg in journey.procedure.messages:
                if not seq_msg.enabled:
                    continue
                    
                # Calculate when this message should be sent
                send_time = journey.started_at + timedelta(hours=seq_msg.delay_hours)
                
                if now >= send_time and seq_msg.message_text not in sent_texts:
                    # Format the message
                    formatted_msg = format_message(
                        seq_msg.message_text,
                        client_name=journey.client.name,
                        review_link=""  # TODO: Add practitioner's review link
                    )
                    
                    # Add panic button if configured
                    if seq_msg.include_panic_button:
                        formatted_msg += "\n\nSomething doesn't feel right? Reply HELP and we'll connect you with your provider immediately."
                    
                    # Send the SMS
                    result = await send_sms(
                        to=journey.client.phone,
                        message=formatted_msg
                    )
                    
                    # Record the sent message
                    sent = SentMessage(
                        journey_id=journey.id,
                        message_text=seq_msg.message_text,
                        twilio_sid=result.get("sid"),
                        status="sent" if result.get("success") else "failed"
                    )
                    session.add(sent)
                    messages_sent += 1
                    
                    logger.info(
                        f"Sent message to {journey.client.name} "
                        f"({journey.client.phone}) for {journey.procedure.name} "
                        f"[delay: {seq_msg.delay_hours}h]"
                    )
            
            # Check if journey is complete (all messages sent)
            total_messages = len([m for m in journey.procedure.messages if m.enabled])
            sent_count = len(journey.sent_messages) + messages_sent  # Include just-sent
            if sent_count >= total_messages:
                journey.completed = True
                logger.info(f"Journey completed for {journey.client.name}")
        
        await session.commit()
        
        if messages_sent > 0:
            logger.info(f"Scheduler sent {messages_sent} messages")


def format_message(template: str, client_name: str = "", review_link: str = "") -> str:
    """Format a message template with client-specific data"""
    return (
        template
        .replace("{client_name}", client_name)
        .replace("{review_link}", review_link)
    )
