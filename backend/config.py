import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
POSTGRES_URL = os.getenv("POSTGRES_URL")

# Only the latest messages are sent to the model, to stay inside its token limits
HISTORY_LIMIT = int(os.getenv("HISTORY_LIMIT", "20"))

if not GROQ_API_KEY:
    raise RuntimeError("GROQ_API_KEY is not set")

if not POSTGRES_URL:
    raise RuntimeError("POSTGRES_URL is not set")

# Some hosts give "postgres://", which SQLAlchemy does not accept
if POSTGRES_URL.startswith("postgres://"):
    POSTGRES_URL = POSTGRES_URL.replace("postgres://", "postgresql://", 1)
