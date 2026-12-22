from datetime import timedelta

from db import SessionLocal
from models import ChatMessage, utc_now


def save_exchange(session_id, user_message, reply):
    """Save the question and the answer together: both are stored or neither"""
    now = utc_now()

    with SessionLocal() as db:
        db.add_all([
            ChatMessage(session_id=session_id, role="user",
                        content=user_message, created_at=now),
            ChatMessage(session_id=session_id, role="assistant",
                        content=reply, created_at=now + timedelta(microseconds=1)),
        ])
        db.commit()


def load_messages(session_id, limit=20):
    """Return the latest `limit` messages of a session, oldest first"""
    with SessionLocal() as db:
        msgs = (
            db.query(ChatMessage)
            .filter(ChatMessage.session_id == session_id)
            .order_by(ChatMessage.created_at.desc())
            .limit(limit)
            .all()
        )

        return [{"role": m.role, "content": m.content} for m in reversed(msgs)]
