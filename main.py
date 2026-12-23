"""Lets `uvicorn main:app` work from the repository root; the app is in backend/."""
import importlib.util
import sys
from pathlib import Path

BACKEND = Path(__file__).resolve().parent / "backend"
sys.path.insert(0, str(BACKEND))  # backend modules import each other by plain name

# loaded under another name, because this file is already called "main"
spec = importlib.util.spec_from_file_location("backend_main", BACKEND / "main.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

app = module.app
