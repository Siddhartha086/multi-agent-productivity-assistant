🚀 Multi-Agent Productivity Assistant
🌐 Live Demo

👉 https://multi-agent-504987541611.asia-south1.run.app

🧠 Overview

This project implements a multi-agent AI system that coordinates multiple specialized agents to complete real-world productivity tasks such as scheduling meetings, sending notifications, and managing follow-ups.

Unlike traditional single-agent systems, this solution uses an LLM-driven orchestrator to dynamically plan and execute multi-step workflows across different agents.

🏗️ Architecture
User Input
    ↓
FastAPI (Cloud Run)
    ↓
Orchestrator Agent (LLM-based decision making)
    ↓
+-----------------------+
|   Sub Agents          |
|-----------------------|
| 📅 Calendar Agent     |
| 📧 Email Agent        |
| 📝 Task Agent         |
+-----------------------+
    ↓
Tools Layer (APIs / Storage)
⚙️ Key Features
✅ Multi-agent coordination
✅ LLM-based decision making (GPT-4o-mini)
✅ Multi-step workflow execution
✅ Tool integration (calendar, task management)
✅ Stateless API with structured responses
✅ Deployed on Google Cloud Run
🔄 Example Workflow
Input:
Schedule a meeting and send email
Execution Steps:
📅 Calendar Agent → Creates meeting event
📧 Email Agent → Sends notification to participants
📝 Task Agent → Creates follow-up task
🧪 Example API Response
{
  "goal": "Schedule a meeting and send email",
  "steps": [
    {
      "agent": "calendar",
      "action": {"event_created": "Meeting scheduled"},
      "status": "success"
    },
    {
      "agent": "email",
      "action": "sent meeting notification email to participants",
      "status": "success"
    },
    {
      "agent": "task",
      "action": {"task_created": "Follow up task"},
      "status": "success"
    }
  ]
}
🔌 API Endpoints
🟢 Health Check
GET /health
🔄 Reset State
POST /reset
⚡ Execute Multi-Agent Workflow
POST /step
Request Body:
{
  "input": "Schedule a meeting and send email"
}
🧰 Tech Stack
Backend: FastAPI
LLM: OpenAI GPT-4o-mini
Deployment: Google Cloud Run
Containerization: Docker
Language: Python
☁️ Deployment

The application is deployed using Google Cloud Run, ensuring:

Scalability
Public accessibility
Stateless execution


📦 Project Structure
multi-agent-system/
│
├── main.py
├── Dockerfile
├── requirements.txt
│
├── orchestrator/
├── agents/
├── tools/
├── utils/
🏆 Highlights
Demonstrates real multi-agent orchestration
Uses LLM reasoning instead of hardcoded logic
Handles multi-step task execution
Built for real-world productivity workflows
🔮 Future Improvements
Integration with real calendar APIs (Google Calendar)
Email delivery via SendGrid / SMTP
Persistent memory (Firestore / DB)
Advanced planning with structured JSON outputs
👨‍💻 Author

Siddhartha Nath

⭐ Final Note

This project showcases how AI agents can collaborate autonomously to solve complex tasks, moving beyond traditional chatbot systems into true multi-agent intelligence.