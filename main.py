from fastapi import FastAPI
from orchestrator.agent import run_agent

app = FastAPI()
state = {}

@app.get("/")
def root():
    return {"message": "Multi-Agent System Running"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/reset")
def reset():
    global state
    state = {}
    return {"message": "reset done"}

@app.post("/step")
def step(input: dict):
    global state
    user_input = input.get("input")

    result = run_agent(state, user_input)

    return {
        "status": "success",
        "result": result
    }