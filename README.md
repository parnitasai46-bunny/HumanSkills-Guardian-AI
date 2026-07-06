# Human Skills Guardian AI

***An AI-powered multi-agent platform that evaluates, verifies, and develops essential human skills through adaptive interviews, evidence analysis, personalized growth planning, and reflective AI reasoning.***

Human Skills Guardian AI is an AI-powered multi-agent assessment platform that evaluates essential human skills through adaptive interviews, resume evidence analysis, intelligent reasoning, personalized growth planning, and AI self-reflection. By utilizing a collaborative network of specialized AI agents, the system conducts interactive interviews, analyzes objective evidence, scores proficiency, suggests growth pathways, and reflects on its own evaluation processes.

---

## ✨ Features

- 🎤 Adaptive AI Behavioral Interview
- 📄 Resume Upload & Evidence Extraction
- 🧠 Assessment of 15 Essential Human Skills
- 🤖 Multi-Agent AI Architecture
- 📊 Interactive Human Skills Radar Chart
- 🌱 Personalized 30-Day & 90-Day Growth Plan
- 🛡 AI Reflection & Fairness Audit
- 📥 Downloadable Assessment Report
- 💬 Conversational Streamlit Interface
- 🔄 Automatic Demo Mode during API Unavailability
- 🖥 Streamlit Web Dashboard

---

🤖 Multi-Agent Architecture

• Interview Agent
• Evidence Agent
• Scoring Agent
• Growth Agent
• Reflection Agent

---

## 🧠 Human Skills Assessed

- 🗣 Communication
- 👥 Leadership
- 🤝 Teamwork
- 💡 Problem Solving
- 🧠 Critical Thinking
- ⚖️ Decision Making
- ⚡ Adaptability
- ❤️ Emotional Intelligence
- 🎨 Creativity
- 🎯 Strategic Thinking
- 📅 Planning
- ⏰ Time Management
- 🔍 Curiosity
- 🌱 Learning Agility
- 🎙 Storytelling

---

## 🏗️ Project Architecture

The application is structured as a multi-agent system:

- **Orchestrator**: Manages state, handles routing, and coordinates interactions between specialized agents.
- **Interview Agent**: Conducts dynamic, empathetic, and scenario-based interviews to assess soft and hard skills.
- **Evidence Agent**: Gathers, extracts, and analyzes supplementary documents (e.g., resumes, code repositories, writing samples) to verify competencies.
- **Scoring Agent**: Evaluates evidence and interview transcripts against standard rubrics to compute objective proficiency scores.
- **Growth Agent**: Generates actionable, personalized feedback and learning journeys tailored to the individual's skill gaps.
- **Reflection Agent**: Analyzes the assessment quality, reviews system decisions, and acts as a metacognitive sanity check.
- **Memory Module**: Maintains short-term conversation context and long-term historical records of user assessments.

---

## 🛠 Tech Stack

**Frontend**
- Streamlit

**Backend**
- Python 3.10+

**AI Model**
- Google Gemini 2.5 Flash

**Frameworks & Libraries**
- Plotly
- Pydantic
- python-dotenv

**Architecture**
- Multi-Agent AI
- Orchestrator Pattern
- Session Memory

---

## 📂 Project Directory Structure

```text
HumanSkills Guardian AI/
├── agents/
│   ├── orchestrator.py        # Co-ordinates the multi-agent workflow
│   ├── interview_agent.py     # Conducts skill assessment interviews
│   ├── evidence_agent.py      # Analyzes external documents/artifacts
│   ├── scoring_agent.py       # Evaluates and scores skill proficiency
│   ├── growth_agent.py        # Suggests personalized growth & learning paths
│   └── reflection_agent.py    # Metacognitive reviewer for system sanity
├── memory/
│   └── memory.py              # Persistent and session-level memory management
├── prompts/                   # Raw system prompts and agent instructions (YAML/txt)
├── frontend/
│   └── app.py                 # Alternative UI prototype
├── docs/                      # Documentation and architecture diagrams
├── tests/                     # Unit and integration test suites
├── .env.example               # Example environment variable configuration
├── .gitignore                 # Files and folders to exclude from version control
├── app.py                     # Main streamlit application
├── main.py                    # CLI entry point
└── requirements.txt           # Python package dependencies
```

---

## 🔄 System Workflow

```text
User
   │
   ▼
Upload Resume (Optional)
   │
   ▼
Adaptive AI Interview
   │
   ▼
Evidence Extraction Agent
   │
   ▼
Human Skills Scoring Agent
   │
   ▼
Growth Planning Agent
   │
   ▼
Reflection Agent
   │
   ▼
Interactive Dashboard
   │
   ▼
Download Assessment Report
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- A Google Gemini API Key

### Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd "HumanSkills Guardian AI"
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # macOS/Linux:
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**
   Copy the example environment file and fill in your Gemini API key:
   ```bash
   cp .env.example .env
   ```

5. **Run the application:**
   - **Frontend (Streamlit):**
     ```bash
     streamlit run app.py
     ```
   - **CLI Mode:**
     ```bash
     python main.py
     ```

---

## 💡 Demo Mode

To ensure uninterrupted demonstrations, the application automatically switches to **Demo Mode** if the Gemini API is temporarily unavailable due to quota limits or connectivity issues.
    This allows the complete assessment pipeline—including scoring, growth planning, visualization, and reporting—to remain fully functional during presentations and testing.
(🎥 Demo : 
No login is required.
Simply launch the application and click Start Assessment to begin the AI-powered interview.)
---

## 🤝 License
This project is licensed under the Apache 2.0 License.

---

🏆 Kaggle AI Agents Intensive Vibe Coding Capstone

This project was developed as a submission for the Kaggle AI Agents: Intensive Vibe Coding Capstone Project (2026) under the Agents for Good track.
      It demonstrates practical applications of multi-agent AI systems for assessing and developing essential human skills through conversational intelligence, evidence-based reasoning, personalized coaching, and reflective AI evaluation.

📌 **Kaggle AI Agent Concepts Demonstrated**

✅ Multi-Agent Architecture

✅ Agent Orchestration

✅ Session Memory

✅ Evidence-based Reasoning

✅ Adaptive Conversational Agent

✅ AI Reflection & Self-Evaluation

✅ Personalized Recommendation Generation

✅ Deployable Streamlit Interface

✅ Google Gemini 2.5 Flash Integration
