from mcp.registry import register_tool

def save_note(note):
    with open("notes.txt", "a") as f:
        f.write(note + "\n")
    return "📝 Note saved"

register_tool("notes.save", save_note)