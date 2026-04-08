from agents.email_agent import handle_email
from agents.calendar_agent import handle_calendar
from agents.task_agent import handle_task
from utils.llm import call_llm

def run_agent(state, user_input):
    state["goal"] = user_input
    steps = []
    
    # 🔥 Track used agents (prevents repetition)
    used_agents = state.get("used_agents", [])

    for _ in range(3):  # limit steps

        decision = call_llm(f"""
You are an intelligent orchestrator.

Goal: {state['goal']}

Available agents:
- calendar → create events
- email → send notifications
- task → manage todos

Rules:
- Do NOT repeat the same agent unnecessarily
- Use multiple agents if needed
- If task is complete, return: done
- Return ONLY one word: calendar / email / task / done

Previous agents used: {used_agents}

What is the NEXT BEST action?
""")

        decision = decision.lower().strip()

        # 🔥 Stop if already used
        if decision in used_agents:
            break

        if "calendar" in decision:
            result = handle_calendar(state)
            used_agents.append("calendar")

        elif "email" in decision:
            result = handle_email(state)
            used_agents.append("email")

        elif "task" in decision:
            result = handle_task(state)
            used_agents.append("task")

        elif "done" in decision:
            break

        else:
            break

        steps.append(result)

    state["used_agents"] = used_agents

    return {
        "goal": state["goal"],
        "steps": steps
    }