# backend/services/notifier_service.py
from backend.config import settings
import logging
from backend.services.mongodb_service import get_db, get_user_by_id

def notify_contacts(incident: dict):
    """
    PoC mock notifier.
    Fetches user's emergency contacts and logs a detailed, realistic message for each.
    """
    db = get_db()
    user_id = incident.get("user_id")
    user = get_user_by_id(db, user_id)

    if not user:
        logging.error(f"Notifier: Could not find user with ID {user_id}")
        return False

    transcript = incident.get("transcript", "No transcript available.")
    location = incident.get("location", "Unknown location.")
    severity = incident.get("final_severity", "N/A")

    if not user.get("emergency_contacts"):
        logging.warning(f"User {user_id} has no emergency contacts configured.")
        return False

    for contact in user["emergency_contacts"]:
        contact_name = contact.get("name")
        contact_phone = contact.get("phone")
        message = (
            f"** SIMULATING NOTIFICATION to {contact_name} at {contact_phone} **\n"
            f"  - Your contact, {user.get('name', 'N/A')}, has triggered a distress alert.\n"
            f"  - Severity: {severity}\n"
            f"  - Message: '{transcript}'\n"
            f"  - Last known location: {location}\n"
            f"****************************************************************"
        )
        print(message)
        logging.info(f"Simulated notification for user {user_id} to contact {contact_name}")

    return True
