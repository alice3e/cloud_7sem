import os

import psycopg
from flask import Flask, request
from psycopg.rows import dict_row

app = Flask(__name__)
database_url = os.environ["DATABASE_URL"]


@app.get("/notes")
def list_notes():
    with psycopg.connect(database_url, row_factory=dict_row) as db:
        return db.execute("SELECT id, text FROM notes ORDER BY id").fetchall()


@app.post("/notes")
def add_note():
    data = request.get_json(silent=True)
    text = data.get("text") if isinstance(data, dict) else None
    if not isinstance(text, str) or not text.strip():
        return {"error": "text must be a non-empty string"}, 400

    with psycopg.connect(database_url, row_factory=dict_row) as db:
        note = db.execute(
            "INSERT INTO notes (text) VALUES (%s) RETURNING id, text", (text.strip(),)
        ).fetchone()
    return note, 201
