# 🚀 Production AI Agent Chatbot (LangGraph + Groq + FastAPI + PostgreSQL + Streamlit)

A production-ready full-stack AI agent chatbot built using LangGraph,
Groq LLM, FastAPI, PostgreSQL, and Streamlit. This system supports
persistent chat memory, multi-session conversations, and scalable
deployment architecture.

------------------------------------------------------------------------

 ## Features

-    Production-ready AI agent using LangGraph
-    Fast inference using the Groq API (openai/gpt-oss-120b)
-    Persistent chat memory using PostgreSQL
-    Multi-session conversation support
-    FastAPI backend with REST API
-    Interactive Streamlit frontend
-    Tool-enabled agent (time, calculator)
-    Modular and scalable architecture
-    Deployment-ready structure

------------------------------------------------------------------------

##  Architecture

Frontend (Streamlit) → FastAPI Backend → LangGraph Agent → Groq LLM →
PostgreSQL

------------------------------------------------------------------------

##  Project Structure

ai-agent/ │ ├── backend/ │ ├── main.py │ ├── agent.py │ ├── db.py │ ├──
models.py │ ├── memory.py │ ├── tools.py │ ├── config.py │ └──
requirements.txt │ ├── frontend/ │ ├── app.py │ └── requirements.txt │
├── .env └── README.md

------------------------------------------------------------------------

##  Tech Stack

AI / LLM: - LangGraph - Groq API (openai/gpt-oss-120b)

Backend: - FastAPI - Python - SQLAlchemy

Frontend: - Streamlit

Database: - PostgreSQL

Deployment: - Docker - Render / Streamlit Cloud

------------------------------------------------------------------------

##  Installation & Setup

1.  Clone Repository
2.  Create virtual environment
3.  Install backend requirements
4.  Setup PostgreSQL database
5.  Configure environment variables
6.  Create database tables
7.  Run FastAPI backend
8.  Run Streamlit frontend

------------------------------------------------------------------------

##  API Endpoint

POST /chat

Request: { "session_id": "123", "message": "Hello" }

Response: { "response": "Hello! How can I help you?" }

------------------------------------------------------------------------

##  Database Schema

Table: chat_messages

Columns: - id - session_id - role - content - created_at

------------------------------------------------------------------------

GitHub:

Repo : https://github.com/Ashutosh863/AI-Agent-Chatbot.git

------------------------------------------------------------------------

## Run locally

Copy `.env.example` to `.env`, add your Groq key, then:

    docker compose up --build

Open http://localhost:8501

## Deploy (free)

1.  Database: create a free PostgreSQL project on Neon and copy its connection string.
2.  Backend: on Render, create a Web Service from this repo, runtime Docker,
    Dockerfile path `Dockerfile.backend`. Set `GROQ_API_KEY` and `POSTGRES_URL`.
3.  Frontend: on Streamlit Community Cloud, deploy `frontend/app.py`. In the app's
    secrets set `API_URL = "https://<your-backend>.onrender.com/chat"`.

The table is created automatically when the backend starts.

One-click links:

- [Deploy the backend to Render](https://render.com/deploy?repo=https://github.com/Ashutosh863/AI-Agent-Chatbot)
- [Deploy the frontend to Streamlit](https://share.streamlit.io/deploy?repository=Ashutosh863/AI-Agent-Chatbot&branch=main&mainModule=frontend/app.py)
