TOOLS = {}

def register_tool(name, func):
    TOOLS[name] = func

def call_tool(name, params):
    if name not in TOOLS:
        raise Exception(f"Tool {name} not found")
    return TOOLS[name](**params)