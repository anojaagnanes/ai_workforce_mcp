from mcp.registry import call_tool

def schedule_agent(skill):
    return call_tool("calendar.check", {"skill": skill})