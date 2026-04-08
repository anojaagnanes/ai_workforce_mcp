# AI Workforce MCP System

An AI-powered workforce management system built with FastAPI, using MCP (Model Context Protocol) for tool integration and agent-based task coordination.

## Features

- **Task Assignment**: Automatically assign tasks to available employees based on skills.
- **Availability Checking**: Check employee availability for specific skills.
- **Note Taking**: Save notes related to tasks or operations.
- **Modular Agents**: Separate agents for scheduling, task assignment, and note management.
- **Tool Registry**: Centralized registry for MCP tools.

## Installation

1. Clone or download the project.
2. Navigate to the project directory:
   ```
   cd ai-workforce-mcp
   ```
3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

1. Run the FastAPI server:
   ```
   uvicorn app:app --reload
   ```
2. The server will start on `http://127.0.0.1:8000`.

### API Endpoints

- **GET /**: Home endpoint with a welcome message.
- **POST /assign**: Assign a task based on a query.
  - Request body: `{"query": "string"}`
  - Example: `{"query": "Assign a backend task"}`

## Project Structure

```
ai-workforce-mcp/
├── app.py                 # Main FastAPI application
├── database.py            # Database models and seeding
├── requirements.txt       # Python dependencies
├── workforce.db           # SQLite database (auto-generated)
├── agents/
│   ├── __init__.py
│   ├── coordinator.py     # Main coordinator agent
│   ├── schedule_agent.py  # Handles availability checks
│   ├── task_agent.py      # Handles task assignments
│   └── notes_agent.py     # Handles note saving
├── tools/
│   ├── __init__.py
│   ├── calendar_tool.py   # Availability checking tool
│   ├── notes_tool.py      # Note saving tool
│   └── task_tool.py       # Task assignment tool
└── mcp/
    ├── __init__.py
    └── registry.py        # Tool registry
```

## Dependencies

- FastAPI
- Uvicorn
- SQLAlchemy
- Pydantic

## Database

The system uses SQLite (`workforce.db`) with a simple `Employee` table. Data is seeded automatically on first run with sample employees.

## Contributing

Feel free to contribute by adding new tools, agents, or features!
