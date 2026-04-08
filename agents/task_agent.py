from tools.task_tool import create_task

def handle_task(state):
    task = create_task("Follow up task")

    return {
        "agent": "task",
        "action": task,
        "status": "success"
    }