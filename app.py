from fastapi import FastAPI
from pydantic import BaseModel

import tools.task_tool
import tools.calendar_tool
import tools.notes_tool

from agents.coordinator import coordinator
from database import seed_data

app = FastAPI()

seed_data()

class RequestModel(BaseModel):
    query: str

@app.get("/")
def home():
    return {"message": "🚀 AI Workforce MCP System Running"}

@app.post("/assign")
def assign_task(req: RequestModel):
    return coordinator(req.query)