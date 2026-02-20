"""
PostCare — Aftercare Messaging Agent for Med Spas & Tattoo Studios
Automated SMS aftercare sequences that keep clients informed and prevent bad reviews.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from contextlib import asynccontextmanager
from apscheduler.schedulers.asyncio import AsyncIOScheduler
import os
import logging
from dotenv import load_dotenv

from models.database import init_db, async_session, Practitioner, Procedure, SequenceMessage
from api.routes import router as api_router
from services.scheduler import check_and_send_due_messages
from services.default_templates import DEFAULT_SEQUENCES

load_dotenv()

# Logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Scheduler
scheduler = AsyncIOScheduler()


async def seed_default_data():
    """Seed the database with a default practitioner and procedure templates"""
    from sqlalchemy import select
    
    async with async_session() as session:
        # Check if already seeded
        result = await session.execute(select(Practitioner))
        if result.scalar_one_or_none():
            return
        
        # Create default practitioner
        practitioner = Practitioner(
            name="Demo Studio",
            business_name="Demo Studio",
            email="demo@example.com",
            phone="+10000000000"
        )
        session.add(practitioner)
        await session.flush()
        
        # Create default procedures with message sequences
        for proc_name, proc_data in DEFAULT_SEQUENCES.items():
            procedure = Procedure(
                practitioner_id=practitioner.id,
                name=proc_name,
                description=proc_data["description"]
            )
            session.add(procedure)
            await session.flush()
            
            for i, msg in enumerate(proc_data["messages"]):
                seq_msg = SequenceMessage(
                    procedure_id=procedure.id,
                    delay_hours=msg["delay_hours"],
                    message_text=msg["message"],
                    include_panic_button=msg.get("panic_button", False),
                    order=i
                )
                session.add(seq_msg)
        
        await session.commit()
        logger.info("Default data seeded successfully")


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup and shutdown events"""
    # Startup
    await init_db()
    await seed_default_data()
    
    # Start the scheduler — check for due messages every 60 seconds
    scheduler.add_job(check_and_send_due_messages, 'interval', seconds=60)
    scheduler.start()
    logger.info("Scheduler started — checking for due messages every 60s")
    
    yield
    
    # Shutdown
    scheduler.shutdown()


app = FastAPI(
    title="PostCare",
    description="Aftercare messaging for med spas & tattoo studios",
    version="0.1.0",
    lifespan=lifespan
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# API routes
app.include_router(api_router, prefix="/api")


@app.get("/")
async def root():
    """Serve the dashboard"""
    return FileResponse("static/index.html")


@app.get("/health")
async def health():
    return {"status": "healthy", "service": "PostCare"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=os.getenv("HOST", "0.0.0.0"),
        port=int(os.getenv("PORT", 8000)),
        reload=True
    )
