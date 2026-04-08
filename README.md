# Multi-Agent Productivity Assistant

## Overview
This project implements a multi-agent AI system that coordinates multiple agents to complete tasks.

## Architecture
- Primary Orchestrator Agent
- Sub Agents:
  - Email Agent
  - Calendar Agent
  - Task Agent

## Features
- Multi-step reasoning loop
- LLM-based decision making
- Tool integration (task + calendar)
- API-based deployment

## API Endpoints

### Health
GET /health

### Reset
POST /reset

### Step
POST /step
{
  "input": "Schedule meeting and notify team"
}

## Deployment
Deployed on Google Cloud Run

## Demo
(Add your video link here)