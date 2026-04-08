from agents.schedule_agent import schedule_agent
from agents.task_agent import task_agent
from agents.notes_agent import notes_agent

def coordinator(user_query: str):

    if "backend" in user_query.lower():
        skill = "backend"
        task = "Backend Development Task"
    elif "frontend" in user_query.lower():
        skill = "frontend"
        task = "Frontend UI Task"
    else:
        skill = "backend"
        task = "General Task"

    availability = schedule_agent(skill)

    if availability["status"] == "available":
        employee = availability["employee"]

        result = task_agent(employee, task)

        notes_agent(f"{employee} assigned to {task}")

        return {
            "status": "success",
            "employee": employee,
            "task": task,
            "message": result
        }

    return {
        "status": "failed",
        "message": "No available employee"
    }