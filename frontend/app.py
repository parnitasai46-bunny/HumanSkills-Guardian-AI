"""
Streamlit Web Frontend for Human Skills Guardian AI.

This file provides a beautiful, interactive web interface for the application.
It allows users to upload documents (resumes, portfolios), participate in interactive
conversational assessments, and view their final skill scores and growth recommendations.
"""

import streamlit as st
import os
import sys
import plotly.graph_objects as go

# Add parent directory to path to allow importing modules from agents/ and memory/
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.orchestrator import AgentOrchestrator

def main():
    st.set_page_config(
        page_title="Human Skills Guardian AI",
        page_icon="🛡️",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # 1. UI Styling / Header
    st.title("🛡️ Human Skills Guardian AI")
    st.markdown(
        """
        ### Kaggle AI Agents Capstone: Agents for Good Track
        Welcome! This multi-agent application assesses, verifies, and nurtures 
        vital human skills such as **Empathy, Communication, Critical Thinking, and Leadership**.
        """
    )
    
    st.divider()

    # Initialize orchestrator state if not present
    if "orchestrator" not in st.session_state:
        # TODO: Load configs/API keys before initializing
        st.session_state.orchestrator = AgentOrchestrator()
        st.session_state.session_id = "test_user_session"
        st.session_state.interview_active = False

    # 2. Sidebar configuration
    with st.sidebar:
        st.header("Setup & Configuration")
        # TODO: Add API key check and config selectors
        st.success("Gemini Configured")
        
        st.subheader("Skills to Evaluate")
        skills_list = ["Communication", "Empathy", "Critical Thinking", "Collaboration", "Leadership"]
        selected_skills = [
            skill for skill in skills_list 
            if st.checkbox(skill, value=(skill in ["Communication", "Critical Thinking"]))
        ]
        
        if st.button("Start Assessment", use_container_width=True):
            st.session_state.interview_active = True
            # TODO: Call orchestrator.start_session()
            st.rerun()

    # 3. Main Dashboard Layout (Split columns for visual separation)
    col_left, col_right = st.columns([3, 2])

    with col_left:
        st.subheader("💬 Assessment Interview")
        if st.session_state.interview_active:
            # TODO: Display chat messages and standard input container
            st.info("The Interview Agent is preparing your first question...")
            
            # Simple chatbot input placeholder
            if prompt := st.chat_input("Response to agent..."):
                st.chat_message("user").write(prompt)
                # TODO: Run next agent turn and show response
        else:
            st.write("Click 'Start Assessment' in the sidebar or upload evidence below to begin.")

    with col_right:
        st.subheader("📁 Evidence Upload")
        uploaded_files = st.file_uploader(
            "Upload CV/resume, writing samples, or project descriptions to verify your skills.",
            accept_multiple_files=True,
            type=["pdf", "docx", "txt", "md"]
        )
        if uploaded_files:
            for file in uploaded_files:
                st.write(f"📄 *Uploaded:* {file.name}")
                # TODO: Pass file to orchestrator.process_evidence_upload()

        st.divider()
        st.subheader("📊 Skill Guardian Assessment Report")
        st.write("Score report and growth plans will appear here once assessment is completed.")
        # TODO: Add scorecard visual representations, bar charts, and growth recommendations

if __name__ == "__main__":
    main()
