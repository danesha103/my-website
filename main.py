import sqlite3
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

app = FastAPI()

def query(sql, params=()):
    con = sqlite3.connect("website.db")
    with con:
        rows = con.execute(sql, params).fetchall()
    con.close()
    return rows

query("""CREATE TABLE IF NOT EXISTS messages
         (id INTEGER PRIMARY KEY, name TEXT, message TEXT)""")

class Message(BaseModel):
    name: str = Field(min_length=1)
    message: str = Field(min_length=1)

@app.get("/")
def home():
    return FileResponse("index.html")

@app.get("/style.css")
def style():
    return FileResponse("style.css")

@app.post("/api/messages")
def add_message(m: Message):
    query("INSERT INTO messages (name, message) VALUES (?, ?)", (m.name, m.message))
    return {"status": "saved"}

@app.get("/api/messages")
def list_messages():
    return query("SELECT * FROM messages")