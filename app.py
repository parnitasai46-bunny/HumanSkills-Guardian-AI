import os
import streamlit as st
import json
import plotly.graph_objects as go

from datetime import datetime
from agents.orchestrator import AgentOrchestrator

st.set_page_config(
    page_title="Human Skills Guardian AI",
    page_icon="🧠",
    layout="wide"
)

with st.sidebar:

    st.image(
        "https://img.icons8.com/color/96/artificial-intelligence.png",
        width=80
    )

    st.title("Human Skills Guardian AI")

    st.success("🟢 System Online")
    st.subheader("Current Stage")

    stage = st.session_state.get("stage", "home").title()

    st.success(stage)

    st.divider()

    st.subheader("Assessment Pipeline")

    pipeline = [
        "🏠 Home",
        "🎤 Interview",
        "📄 Evidence",
        "📊 Skill Scoring",
        "🌱 Growth Plan",
        "🛡 Reflection"
    ]

    for item in pipeline:
        st.write(item)

    st.divider()

    st.subheader("AI Stack")

    st.write("🤖 Gemini 2.5 Flash")

    st.write("🧠 Multi-Agent AI")

    st.write("⚡ Streamlit")

    st.write("📈 Plotly")

    st.divider()

    st.caption("Version 1.0")

# -------------------------
# Session State
# -------------------------

if "started" not in st.session_state:
    st.session_state.started = False

if "agent" not in st.session_state:
    st.session_state.agent = AgentOrchestrator()

if "stage" not in st.session_state:
    st.session_state.stage = "home"

if "messages" not in st.session_state:
    st.session_state.messages = []

# -------------------------
# HOME PAGE
# -------------------------

if not st.session_state.started:

    st.title("🧠 Human Skills Guardian AI")
    st.info(
        "An AI-powered behavioral assessment platform that evaluates essential human skills using adaptive interviews, evidence extraction, multi-agent reasoning and personalized growth recommendations."
    )

    st.markdown("""
## Welcome!

Human Skills Guardian AI is an intelligent multi-agent system that evaluates **15 essential human skills** through adaptive behavioral interviews, evidence extraction, AI reasoning, personalized growth planning, and self-reflection.

Unlike traditional assessments, this system combines multiple AI agents to:

✅ Conduct behavioral interviews

✅ Extract evidence from responses

✅ Score human skills

✅ Generate personalized growth plans

✅ Audit its own assessment for fairness and bias


---

Click the button below to begin your assessment.
""")
    st.success(
        "✨ AI Interview + Resume Analysis + Multi-Agent Reasoning + Personalized Growth Plan"
    )

    st.markdown("### Human Skills Assessed")

    skills = [
        "Communication",
        "Leadership",
        "Teamwork",
        "Problem Solving",
        "Critical Thinking",
        "Decision Making",
        "Adaptability",
        "Emotional Intelligence",
        "Creativity",
        "Strategic Thinking",
        "Planning",
        "Time Management",
        "Curiosity",
        "Learning Agility",
        "Storytelling"
    ]

    cols = st.columns(3)

    for i, skill in enumerate(skills):
        cols[i % 3].write(f"✅ {skill}")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Skills", "15")

    c2.metric("AI Agents", "5")

    c3.metric("Interview", "Adaptive")

    c4.metric("Report", "Instant")

    # -----------------------------
    # Resume Upload
    # -----------------------------

    st.subheader("📄 Upload Resume (Optional)")

    st.caption(
        "Supports PDF or TXT. Resume evidence will be combined with interview responses."
    )

    uploaded_resume = st.file_uploader(
        "Upload your Resume (PDF or TXT)",
        type=["pdf", "txt"]
    )
    st.markdown("<br>", unsafe_allow_html=True)

    if uploaded_resume:

        os.makedirs("uploads", exist_ok=True)

        file_path = os.path.join(
            "uploads",
            uploaded_resume.name
        )

        with open(file_path, "wb") as f:
            f.write(uploaded_resume.getbuffer())

        st.session_state.resume_path = file_path

        st.success("✅ Resume uploaded successfully!")

    col1, col2, col3 = st.columns([1,2,1])

    with col2:
        if st.button("🚀 Start Assessment", use_container_width=True):
            st.session_state.started = True
            st.session_state.stage = "interview"

            # Process uploaded resume if available
            if "resume_path" in st.session_state:
                st.session_state.agent.process_evidence_upload(
                st.session_state.resume_path,
                "resume"
            )
            st.rerun()

        st.divider()

        st.caption(
            "Built with Streamlit • Gemini 2.5 Flash • Multi-Agent AI • Human Skills Guardian AI © 2026"
        )

# -------------------------
# INTERVIEW
# -------------------------

else:

    st.title("🎤 AI Interview")
    st.info(
        "Answer naturally using real experiences. There are no right or wrong answers."
    )
    st.caption("Behavioral interview powered by Gemini 2.5 Flash")

    # Generate the first interview question only once
    if not st.session_state.messages:

        first_question = st.session_state.agent.run_next_step()

        if first_question["stage"] == "interview":

            st.session_state.messages.append({
                "role": "assistant",
                "content": first_question["question"]
            })

            st.rerun()

    progress = min(
        st.session_state.agent.question_count /
        st.session_state.agent.max_questions,
        1.0
    )

    st.progress(progress)
    current_question = min(
        st.session_state.agent.question_count + 1,
        st.session_state.agent.max_questions
    )

    st.caption(
        f"Question {current_question} of {st.session_state.agent.max_questions}"
    )

    

    # Display previous messages
    for msg in st.session_state.messages:

        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # User input
    prompt = st.chat_input("Type your answer here...")

    if prompt:

        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        with st.spinner("🤖 AI is analyzing your response..."):
            result = st.session_state.agent.run_next_step(prompt)

        stage = result["stage"]

        # -----------------------------
        # Interview continues normally
        # -----------------------------

        if stage == "interview":

            st.session_state.messages.append({
                "role": "assistant",
                "content": result["question"]
            })

            st.rerun()

        # -----------------------------
        # Interview finished
        # -----------------------------

        st.session_state.messages.append({
            "role": "assistant",
            "content": "✅ Interview completed.\n\nGenerating assessment..."
        })

        # Continue automatically
        while True:

            result = st.session_state.agent.run_next_step()

            stage = result["stage"]
            st.session_state.stage = stage

            if stage == "evidence":

                st.session_state.messages.append({
                    "role":"assistant",
                    "content":"📄 Extracting evidence..."
                })

                if "evidence" in result:
                    st.session_state.evidence = result["evidence"]

            elif stage == "scoring":

                st.session_state.messages.append({
                    "role":"assistant",
                    "content":"📊 Scoring skills..."
                })

                if "scores" in result:
                    st.session_state.scores = result["scores"]

            elif stage == "growth":

                st.session_state.messages.append({
                    "role":"assistant",
                    "content":"🌱 Creating growth roadmap..."
                })

                if "growth" in result:
                    st.session_state.growth = result["growth"]

            elif stage == "reflection":

                st.session_state.messages.append({
                    "role":"assistant",
                    "content":"🛡 Running fairness audit..."
                })

                if "audit" in result:
                    st.session_state.audit = result["audit"]

            elif stage == "complete":

                break

        st.rerun()

    if "scores" in st.session_state:

        st.divider()

        st.markdown("# 📊 Human Skills Assessment Report")
        st.caption("Generated using AI Interview + Resume Evidence + Multi-Agent Assessment")

        report = st.session_state.scores
        
        average_score = sum(skill.score for skill in report.scores) / len(report.scores)

        c1, c2, c3 = st.columns(3)

        with c1: 
            st.metric(
                "🏆 Overall Score",
                f"{average_score:.1f}/10"
            )
            st.progress(average_score / 10)

        with c2:
            st.metric(
                "Skills Evaluated",
                len(report.scores)
            )

        high = len([s for s in report.scores if s.score >= 8])

        with c3:
            st.metric(
                "Strong Skills",
                high
            )

        if average_score >= 9:
            st.success("★★★★★ Outstanding Human Skills")
        elif average_score >= 8:
            st.success("★★★★☆ Excellent Human Skills")
        elif average_score >= 7:
            st.info("★★★☆☆ Good Human Skills")
        else:
            st.warning("★★☆☆☆ Needs Improvement")

        # -----------------------------
        # Radar Chart
        # -----------------------------

        skills = [skill.skill for skill in report.scores]
        scores = [skill.score for skill in report.scores]

        # Close the radar polygon
        skills.append(skills[0])
        scores.append(scores[0])

        fig = go.Figure()

        fig.add_trace(
            go.Scatterpolar(
                r=scores,
                theta=skills,
                fill="toself",
                name="Human Skills"
            )
        )

        fig.update_layout(
            title="🧠 Human Skills Profile",
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0,10]
                )
            ),
            showlegend=False,
            height=600
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


        for skill in report.scores:

            with st.container(border=True):

                c1, c2 = st.columns([2,1])

                with c1:
                    stars = "⭐" * round(skill.score)
                    st.subheader(f"{skill.skill} {stars}")
                    st.progress(skill.score / 10)

                with c2:
                    st.metric("Score", f"{skill.score}/10")

                st.write(f"**Confidence:** {skill.confidence}")
                if skill.confidence == "High":
                    st.success("Evidence Strength: Strong")
                elif skill.confidence == "Medium":
                    st.warning("Evidence Strength: Moderate")
                else:
                    st.error("Evidence Strength: Limited")

                st.write("**Assessment**")
                st.write(skill.justification)

                st.write("**Recommended Improvement**")
                st.success(skill.improvement)

        st.subheader("🌟 Overall Strengths")

        for s in report.overall_strengths:
            st.success(s)

        st.subheader("📈 Areas for Improvement")

        for w in report.overall_weaknesses:
            st.warning(w)

        st.info(report.overall_summary)

    if "growth" in st.session_state:

        growth = st.session_state.growth

        st.markdown("# 🌱 Personalized Growth Plan")

        st.success("### 📅 30-Day Action Plan")

        for item in growth.plan_30_days:
            st.write("✅", item)

        st.info("### 🚀 90-Day Roadmap")

        for item in growth.plan_90_days:
            st.write("🚀", item)

        st.warning("### 📚 Recommended Resources")

        for item in growth.resources:
            st.write("📚", item)

    if "audit" in st.session_state:

        audit = st.session_state.audit

        st.markdown("# 🛡 AI Reflection")

        if audit.approved:
            st.success("Assessment Approved")
            if "celebrated" not in st.session_state:
                st.balloons()
                st.session_state.celebrated = True
            st.success("🎉 Assessment completed successfully!")
        else:
            st.warning("Assessment needs review")

        st.write("### Issues")

        for issue in audit.issues:
            st.markdown(f"• {issue}")

        st.write("### Recommendations")

        for rec in audit.recommendations:
            st.write("-", rec)

        st.metric("Audit Confidence", audit.confidence)
    
        st.divider()

        st.caption(
            "Human Skills Guardian AI • Built using Streamlit + Gemini 2.5 Flash + Multi-Agent Architecture"
        )

    if "scores" in st.session_state:

        report_data = {}

        if "scores" in st.session_state:
            report_data["scores"] = st.session_state.scores.model_dump()

        if "growth" in st.session_state:
            report_data["growth"] = st.session_state.growth.model_dump()

        if "audit" in st.session_state:
            report_data["audit"] = st.session_state.audit.model_dump()


        filename = (
            f"HumanSkillsGuardian_Report_"
            f"{datetime.now().strftime('%Y%m%d_%H%M')}.json"
        )

        st.download_button(
            "📄 Download Assessment Report",
            json.dumps(report_data, indent=4),
            file_name=filename,
            mime="application/json"
        )

        st.success(
            "Thank you for completing the Human Skills Guardian AI Assessment!"
        )

        st.info(
            "Use this report to understand your strengths, identify growth opportunities, and track your development over time."
        )

        st.divider()

        st.caption(
            "© 2026 Human Skills Guardian AI | Powered by Gemini 2.5 Flash | Streamlit | Multi-Agent Architecture"
        )