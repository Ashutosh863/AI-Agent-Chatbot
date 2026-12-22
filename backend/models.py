from sqlalchemy import Column, String, Text, DateTime
import uuid
from datetime import datetime, timezone
from db import Base


def utc_now():
    # stored without timezone, to match the existing column type
    return datetime.now(timezone.utc).replace(tzinfo=None)


class ChatMessage(Base):
    __tablename__ = "chat_messages"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    session_id = Column(String, index=True)
    role = Column(String)
    content = Column(Text)
    created_at = Column(DateTime, default=utc_now)
