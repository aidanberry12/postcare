"""
Database models for the Aftercare Agent
"""

from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, Float, ForeignKey, JSON, create_engine
from sqlalchemy.orm import relationship, declarative_base, sessionmaker
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from datetime import datetime
import os

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./aftercare.db")

engine = create_async_engine(DATABASE_URL, echo=False)
async_session = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

Base = declarative_base()


class Practitioner(Base):
    """A practitioner/studio using the platform"""
    __tablename__ = "practitioners"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(255), nullable=False)
    business_name = Column(String(255))
    email = Column(String(255), unique=True)
    phone = Column(String(20))
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    procedures = relationship("Procedure", back_populates="practitioner")
    clients = relationship("Client", back_populates="practitioner")


class Procedure(Base):
    """A procedure type (e.g., Botox, Tattoo, Filler)"""
    __tablename__ = "procedures"

    id = Column(Integer, primary_key=True, autoincrement=True)
    practitioner_id = Column(Integer, ForeignKey("practitioners.id"), nullable=False)
    name = Column(String(255), nullable=False)  # e.g., "Botox", "Lip Filler", "Tattoo"
    description = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    practitioner = relationship("Practitioner", back_populates="procedures")
    messages = relationship("SequenceMessage", back_populates="procedure", order_by="SequenceMessage.delay_hours")
    client_journeys = relationship("ClientJourney", back_populates="procedure")


class SequenceMessage(Base):
    """A single message in an aftercare sequence"""
    __tablename__ = "sequence_messages"

    id = Column(Integer, primary_key=True, autoincrement=True)
    procedure_id = Column(Integer, ForeignKey("procedures.id"), nullable=False)
    delay_hours = Column(Float, nullable=False)  # Hours after procedure to send
    message_text = Column(Text, nullable=False)
    include_panic_button = Column(Boolean, default=False)  # Add "something's wrong" option
    order = Column(Integer, default=0)
    enabled = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    procedure = relationship("Procedure", back_populates="messages")


class Client(Base):
    """A client who received a procedure"""
    __tablename__ = "clients"

    id = Column(Integer, primary_key=True, autoincrement=True)
    practitioner_id = Column(Integer, ForeignKey("practitioners.id"), nullable=False)
    name = Column(String(255), nullable=False)
    phone = Column(String(20), nullable=False)
    email = Column(String(255))
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    practitioner = relationship("Practitioner", back_populates="clients")
    journeys = relationship("ClientJourney", back_populates="client")


class ClientJourney(Base):
    """An active aftercare journey for a client"""
    __tablename__ = "client_journeys"

    id = Column(Integer, primary_key=True, autoincrement=True)
    client_id = Column(Integer, ForeignKey("clients.id"), nullable=False)
    procedure_id = Column(Integer, ForeignKey("procedures.id"), nullable=False)
    started_at = Column(DateTime, default=datetime.utcnow)
    completed = Column(Boolean, default=False)
    paused = Column(Boolean, default=False)
    concern_flagged = Column(Boolean, default=False)  # Client hit "something's wrong"
    concern_note = Column(Text)
    
    # Relationships
    client = relationship("Client", back_populates="journeys")
    procedure = relationship("Procedure", back_populates="client_journeys")
    sent_messages = relationship("SentMessage", back_populates="journey")


class SentMessage(Base):
    """Record of a sent SMS"""
    __tablename__ = "sent_messages"

    id = Column(Integer, primary_key=True, autoincrement=True)
    journey_id = Column(Integer, ForeignKey("client_journeys.id"), nullable=False)
    message_text = Column(Text, nullable=False)
    sent_at = Column(DateTime, default=datetime.utcnow)
    twilio_sid = Column(String(255))  # Twilio message SID
    status = Column(String(50), default="sent")  # sent, delivered, failed
    
    # Relationships
    journey = relationship("ClientJourney", back_populates="sent_messages")


async def init_db():
    """Create all tables"""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def get_db():
    """Dependency for FastAPI routes"""
    async with async_session() as session:
        try:
            yield session
        finally:
            await session.close()
