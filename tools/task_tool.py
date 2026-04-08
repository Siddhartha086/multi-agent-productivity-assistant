tasks = []

def create_task(task_name):
    tasks.append(task_name)
    return {"task_created": task_name}