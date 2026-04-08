from mcp.registry import register_tool

def assign_task(employee, task):
    return f"✅ Task '{task}' assigned to {employee}"

register_tool("task.assign", assign_task)