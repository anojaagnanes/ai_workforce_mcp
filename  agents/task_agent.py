from mcp.registry import call_tool

def task_agent(employee, task):
    return call_tool("task.assign", {
        "employee": employee,
        "task": task
    })