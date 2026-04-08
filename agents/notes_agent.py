from mcp.registry import call_tool

def notes_agent(note):
    return call_tool("notes.save", {"note": note})
