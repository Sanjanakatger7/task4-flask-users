# Task 4 — Flask REST API (Users)

Simple REST API that manages user data in memory.

## Endpoints
- `GET /users` — list all users
- `GET /users/<id>` — get a user
- `POST /users` — create user (JSON: {"name":"", "email":""})
- `PUT /users/<id>` — update user (JSON partial or full)
- `DELETE /users/<id>` — delete user

## Run (PC)
```bash
python3 -m venv venv
source venv/bin/activate      # (Windows: venv\Scripts\activate)
pip install -r requirements.txt
python app.py
