# Online Proctoring System (Short Guide)

An AI-powered proctoring system with admin dashboard and student monitoring.

- Backend: FastAPI + SQLite (`backend/`)
- Frontend: React + Vite (`frontend/`)
- API base URL: `VITE_API_URL` (defaults to `http://127.0.0.1:8000`)

See `HOW_TO_RUN.md` for step-by-step commands. See `REQUIREMENTS.md` for dependencies.

## Key Features
- Admin signup with OTP verification, login, exam/session management
- Real-time proctoring: face detection, attention, violations (mouse/tab)
- WebSocket-based admin live status

## Notes
- For local development, OTP is printed in backend logs if SMTP env vars aren’t set.
- Database file: `backend/proctoring.db` (SQLite)
