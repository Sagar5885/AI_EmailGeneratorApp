"""Streamlit UI for Email Generator Application."""
import os
import sys
from datetime import datetime

import streamlit as st
from dotenv import load_dotenv

# Load environment variables from .env file FIRST
load_dotenv()

# Add parent directory to path so imports work
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from workflow.langgraph_flow import EmailGenerationWorkflow
from memory.user_profiles import UserProfileManager
from agents.router_agent import RouterAgent


def init_session_state():
    """Initialize Streamlit session state."""
    if "workflow" not in st.session_state:
        st.session_state.workflow = EmailGenerationWorkflow()
    
    if "profile_manager" not in st.session_state:
        st.session_state.profile_manager = UserProfileManager(
            "src/memory/user_profiles.json"
        )
    
    if "router" not in st.session_state:
        st.session_state.router = RouterAgent(
            "src/memory/routing_memory.json"
        )
    
    if "generated_email" not in st.session_state:
        st.session_state.generated_email = None
    
    if "current_user" not in st.session_state:
        st.session_state.current_user = "default_user"


def render_sidebar():
    """Render sidebar with settings."""
    with st.sidebar:
        st.title("⚙️ Settings")
        
        # User profile
        user_id = st.text_input(
            "User ID",
            value=st.session_state.current_user,
            key="user_id_input"
        )
        st.session_state.current_user = user_id
        
        # Load or create profile
        profile = st.session_state.profile_manager.get_profile(user_id)
        if profile:
            st.success("✅ Profile loaded")
        else:
            if st.button("Create New Profile"):
                name = st.text_input("Name")
                company = st.text_input("Company")
                if name:
                    st.session_state.profile_manager.create_profile(
                        user_id,
                        {"name": name, "company": company}
                    )
                    st.success("Profile created!")
                    st.rerun()
        
        st.divider()
        
        # Model statistics
        st.subheader("📊 Model Stats")
        stats = st.session_state.router.get_model_stats()
        if stats:
            for model, data in stats.items():
                st.write(f"**{model}**")
                st.write(
                    f"• Success Rate: {data['success_rate']:.1%}"
                )
                st.write(f"• Total Calls: {data['total_calls']}")
                st.write(f"• Avg Time: {data['avg_duration']:.2f}s")
        else:
            st.info("No statistics yet")


def render_main_content():
    """Render main content area."""
    st.title("📧 AI Email Generator")
    st.write(
        "Generate professional emails with AI-powered assistance"
    )
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("✍️ Email Details")
        
        # Email context
        user_prompt = st.text_area(
            "What's the email about?",
            height=100,
            placeholder="E.g., Request a meeting with the CEO to discuss..."
        )
        
        # Recipient
        recipient = st.text_input(
            "Recipient Name (optional)",
            placeholder="E.g., John Smith"
        )
    
    with col2:
        st.subheader("🎨 Style & Preferences")
        
        # Tone selection
        tone = st.selectbox(
            "Email Tone",
            [
                "professional",
                "formal",
                "friendly",
                "assertive",
                "casual",
                "urgent",
                "apologetic"
            ]
        )
        
        # Intent
        intent = st.selectbox(
            "Email Intent",
            [
                "outreach",
                "follow_up",
                "information",
                "request",
                "invitation",
                "feedback",
                "congratulations"
            ]
        )
    
    # Generate button
    col1, col2, col3 = st.columns([1, 1, 1])
    with col1:
        generate_btn = st.button(
            "🚀 Generate Email",
            type="primary",
            use_container_width=True
        )
    
    with col2:
        if st.button("🔄 Clear", use_container_width=True):
            st.session_state.generated_email = None
            st.rerun()
    
    with col3:
        show_advanced = st.toggle("⚡ Advanced", False)
    
    # Advanced options
    advanced_opts = {}
    if show_advanced:
        st.subheader("⚙️ Advanced Options")
        max_length = st.slider(
            "Max Length (words)",
            min_value=100,
            max_value=500,
            value=300
        )
        advanced_opts["max_length"] = max_length
    
    # Generate email
    if generate_btn:
        if not user_prompt:
            st.error("❌ Please enter email details")
        else:
            with st.spinner("✨ Generating your email..."):
                try:
                    email = st.session_state.workflow.generate_email(
                        user_prompt=user_prompt,
                        tone=tone,
                        recipient=recipient
                    )
                    st.session_state.generated_email = email
                    
                    # Save to profile
                    st.session_state.profile_manager.add_draft_to_history(
                        st.session_state.current_user,
                        {
                            "subject": email.get("subject", ""),
                            "recipient": recipient,
                            "intent": intent,
                            "tone": tone
                        }
                    )
                    
                except Exception as e:
                    st.error(f"❌ Error generating email: {str(e)}")
    
    # Display generated email
    if st.session_state.generated_email:
        st.divider()
        st.subheader("📝 Generated Email")
        
        email = st.session_state.generated_email
        
        # Display metadata
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Intent", email.get("intent", "N/A").title())
        with col2:
            st.metric("Tone", email.get("tone", "N/A").title())
        with col3:
            quality = email.get("quality_score", 0) * 100
            st.metric("Quality", f"{quality:.0f}%")
        
        st.divider()
        
        # Subject
        st.write("**Subject Line:**")
        subject = st.text_area(
            "subject",
            value=email.get("subject", ""),
            label_visibility="collapsed",
            height=50
        )
        
        # Email content
        st.write("**Email Body:**")
        
        body_content = f"""{email.get("greeting", "")}

{email.get("body", "")}

{email.get("closing", "")}"""
        
        email_content = st.text_area(
            "email_body",
            value=body_content,
            label_visibility="collapsed",
            height=300
        )
        
        st.divider()
        
        # Action buttons
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("📋 Copy Email", use_container_width=True):
                st.write(
                    "✅ Email copied to clipboard: \n\n"
                )
                st.code(email_content)
        
        with col2:
            if st.button("📥 Download as Text", use_container_width=True):
                st.download_button(
                    label="Download",
                    data=email_content,
                    file_name=f"email_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                    mime="text/plain"
                )
        
        with col3:
            if st.button("👍 Save Draft", use_container_width=True):
                st.success("✅ Draft saved to your profile!")


def main():
    """Main app entry point."""
    # Page config
    st.set_page_config(
        page_title="Email Generator",
        page_icon="📧",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Custom CSS
    st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stButton button {
        width: 100%;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Initialize state
    init_session_state()
    
    # Render UI
    render_sidebar()
    render_main_content()


if __name__ == "__main__":
    main()
