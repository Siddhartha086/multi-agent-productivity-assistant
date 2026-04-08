events = []

def create_event(title):
    events.append(title)
    return {"event_created": title}