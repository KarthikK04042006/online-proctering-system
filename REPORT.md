# Online Proctoring System — Project Report

Authors: Your Name

Institution: B.M.S College of Engineering

Date: 

---

## Abstract

This document reports on the Online Proctoring System developed in this repository. The system provides real-time AI-powered monitoring for remote exams: face detection, head-pose and gaze tracking, device detection, and violation tracking (mouse-out and tab switching). The report describes the system design, implementation details, evaluation approach, instructions to run the system, and suggestions for future work.

## 1. Introduction

Remote exam proctoring is essential for maintaining academic integrity in online assessments. This project implements a full-stack proctoring solution combining a FastAPI Python backend (for AI analysis and session management) and a React + Vite frontend (for student and admin interfaces). The backend analyses webcam frames submitted by clients and records events and violations to a SQLite database. Admins can create and monitor custom exam sessions in real time.

## 2. System Overview

- Backend: FastAPI server that exposes REST endpoints and a WebSocket endpoint for live admin updates. Key modules: `main.py`, `database.py`, `auth.py`, `app/analyze_frame.py`, `app/head_pose.py`, and `app/face_verification.py`.
- Frontend: React + Vite application with pages for `AdminDashboard`, `StudentDashboard`, authentication, and exam-taking UI.
- Database: SQLite (migrations handled by `migrate_database.py`).
- Models: A pre-trained object/face model `object_detection_model.pt` is included for device/face detection.

## 3. Implementation Details

### 3.1 Backend

The backend runs a FastAPI app (`backend/main.py`). Key behaviours:

- Receives frames via `/api/submit-frame` (base64-encoded images). The frame is decoded with OpenCV and passed to `analyze_frame()` for AI analysis.
- `analyze_frame()` returns a structured result with `num_faces`, `attention_score`, `device` detections, and `state` (`focused`, `distracted`, `away`, etc.). These events are saved using the database layer `db`.
- Violation endpoints (`/api/submit-violation`) record mouse-out and tab-switch events.
- Session lifecycle endpoints: `/api/start-session`, `/api/stop-session`, and `/api/student-login`.
- WebSocket endpoint `/ws/{client_id}` is used to push live status updates to admin clients.

Relevant file: `backend/main.py`

### 3.2 Frontend

The frontend is written in TypeScript + React and bundled with Vite. It provides:

- Admin pages to create exams, set thresholds, and monitor live student stats.
- Student pages to join an exam, grant camera access, and submit frames automatically during the exam. The frontend also detects tab switches and mouse-out events and reports them to the backend.

Relevant files: `frontend/src/pages/AdminDashboard.tsx`, `frontend/src/pages/StudentDashboard.tsx`, `frontend/src/components/*`.

### 3.3 AI Components

- `app/analyze_frame.py` — main frame analysis pipeline (face detection, gaze/head pose, device detection, attention scoring).
- `app/face_verification.py` — verification utilities (loads model once for efficiency).
- Pretrained model file: `backend/object_detection_model.pt`.

## 4. Data Storage and Events

- The database layer `database.py` uses SQLite as a single source of truth. Sessions, students, events, and violation counts are persisted.
- The backend uses the DB for thresholds checks (max multiple faces, max device detections, max mouse-out, max tab-switch). This ensures correctness across process restarts.

## 5. How to Run (summary)

Detailed instructions are in `HOW_TO_RUN.md` and `README.md`. Short summary:

1. Backend

```bash
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1   # Windows PowerShell
pip install -r requirements.txt
python migrate_database.py
python main.py
```

2. Frontend

```bash
cd frontend
npm install
npm run dev
```

Open the frontend URL (typically `http://localhost:5173`) and backend (typically `http://localhost:8000`).

## 6. Screenshots (placeholders)

Include the following screenshots to complete the report. Place image files in `report_images/` and use the filenames below.

- `report_images/admin_dashboard.png` — Admin dashboard with live students and counters.
- `report_images/student_exam_view.png` — Student screen with camera preview and question area.
- `report_images/frame_analysis_example.png` — Example frame with overlay showing face box, gaze vector, and detected device.

Example Markdown embedding:

![Admin Dashboard](report_images/admin_dashboard.png)

If you want, I can capture these screenshots if you start the frontend locally and tell me the URL or provide the images; otherwise place them in `report_images/` and convert the Markdown to PDF.

## 7. Evaluation and Results

This repository includes simple logging and metrics via saved events (attention score, violation counts). To evaluate:

1. Run a controlled session with test students.
2. Collect events from `db.get_session_events(session_id, roll_no)`.
3. Compute average attention, counts of distractions, multiple faces, device detections, and violations.

An example result summary would include a table of students vs metrics and charts (attention over time, violation counts). You can export `events.jsonl` from `logs/` for offline analysis.

## 8. Limitations and Future Work

- Face verification and spoof detection can be improved (liveness checks).
- More robust gaze/head-pose models would improve attention scoring accuracy.
- Add encrypted transport and authentication for production deployments.
- Add scalable backend (replace SQLite with PostgreSQL and add worker queue for frame analysis).

## 9. Appendix — File Map

- `backend/` — API server, AI pipeline, models
- `frontend/` — React UI
- `logs/events.jsonl` — raw events log
- `backend/object_detection_model.pt` — pretrained object model

---

### Conversion to PDF/DOCX

To generate a PDF from this Markdown file, run locally (requires `pandoc` and a PDF engine):

```bash
pandoc REPORT.md -o REPORT.pdf --from markdown -V geometry:margin=1in
```

To create a DOCX:

```bash
pandoc REPORT.md -o REPORT.docx
```

If you want, I can also generate a ready-to-download PDF in the repository — tell me if you want me to attempt conversion here and I'll add a script to do it.
