from tools.calendar_tool import create_event

def handle_calendar(state):
    event = create_event("Meeting scheduled")

    return {
        "agent": "calendar",
        "action": event,
        "status": "success"
    }