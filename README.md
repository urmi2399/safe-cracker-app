# Safe Cracker Full Stack App

## What this does
- Flask backend exposes `POST /api/crack_safe/`
- Frontend page sends a 10-digit `actual_combination` and displays:
  - attempts
  - time_taken (seconds)

## Run backend

From the project root:

```bash
cd backend
python -m venv .venv
# Windows:
# .venv\Scripts\activate
# macOS/Linux:
# source .venv/bin/activate

pip install -r requirements.txt
python app.py
