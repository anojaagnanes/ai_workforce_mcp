from mcp.registry import register_tool
from database import SessionLocal, Employee

def check_availability(skill):
    db = SessionLocal()
    employee = db.query(Employee).filter_by(skill=skill, availability="available").first()
    db.close()

    if employee:
        return {"status": "available", "employee": employee.name}
    return {"status": "unavailable"}

register_tool("calendar.check", check_availability)