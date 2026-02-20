"""
SMS Service using Twilio
"""

import os
from twilio.rest import Client
from typing import Optional
import logging

logger = logging.getLogger(__name__)

# Twilio client (lazy init)
_client: Optional[Client] = None


def get_twilio_client() -> Client:
    global _client
    if _client is None:
        account_sid = os.getenv("TWILIO_ACCOUNT_SID")
        auth_token = os.getenv("TWILIO_AUTH_TOKEN")
        if not account_sid or not auth_token:
            raise ValueError("TWILIO_ACCOUNT_SID and TWILIO_AUTH_TOKEN must be set")
        _client = Client(account_sid, auth_token)
    return _client


async def send_sms(to: str, message: str, practitioner_phone: Optional[str] = None) -> dict:
    """
    Send an SMS via Twilio.
    
    Args:
        to: Recipient phone number (E.164 format)
        message: Message text
        practitioner_phone: Optional override for sending number
    
    Returns:
        dict with sid and status
    """
    try:
        client = get_twilio_client()
        from_number = practitioner_phone or os.getenv("TWILIO_PHONE_NUMBER")
        
        msg = client.messages.create(
            body=message,
            from_=from_number,
            to=to
        )
        
        logger.info(f"SMS sent to {to}: SID={msg.sid}")
        return {"sid": msg.sid, "status": msg.status, "success": True}
        
    except Exception as e:
        logger.error(f"SMS failed to {to}: {str(e)}")
        return {"sid": None, "status": "failed", "error": str(e), "success": False}


async def send_panic_alert(
    practitioner_phone: str, 
    client_name: str, 
    client_phone: str, 
    procedure: str
) -> dict:
    """
    Send an urgent alert to the practitioner when a client flags a concern.
    """
    message = (
        f"⚠️ AFTERCARE ALERT\n\n"
        f"Client: {client_name}\n"
        f"Phone: {client_phone}\n"
        f"Procedure: {procedure}\n\n"
        f"Client replied with a concern about their recovery. "
        f"Please reach out to them ASAP."
    )
    
    return await send_sms(to=practitioner_phone, message=message)
