import streamlit as st
from auth import authenticate_user, register_user, hash_password
from database import init_db, save_assessment, get_user_assessments
from scoring import calculate_scores, get_risk_level
from insights import generate_insight
import pandas as pd
from datetime import datetime

# Initialize database
init_db()

# Page configuration
st.set_page_config(
    page_title="EGISF – Smart Governance Diagnostic",
    page_icon="📊",
    layout="wide"
)

# Initialize session state
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'username' not in st.session_state:
    st.session_state.username = None
if 'page' not in st.session_state:
    st.session_state.page = 'login'
if 'project_info' not in st.session_state:
    st.session_state.project_info = {}
if 'responses' not in st.session_state:
    st.session_state.responses = {}

def logout():
    st.session_state.logged_in = False
    st.session_state.username = None
    st.session_state.page = 'login'
    st.session_state.project_info = {}
    st.session_state.responses = {}
    st.rerun()

def login_page():
    st.title("EGISF – Smart Governance Diagnostic")
    st.subheader("Login")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        
        col_login, col_register = st.columns(2)
        
        with col_login:
            if st.button("Login", use_container_width=True):
                if authenticate_user(username, password):
                    st.session_state.logged_in = True
                    st.session_state.username = username
                    st.session_state.page = 'project_info'
                    st.rerun()
                else:
                    st.error("Invalid credentials")
        
        with col_register:
            if st.button("Register", use_container_width=True):
                st.session_state.page = 'register'
                st.rerun()

def register_page():
    st.title("EGISF – Smart Governance Diagnostic")
    st.subheader("Register")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        password_confirm = st.text_input("Confirm Password", type="password")
        
        col_reg, col_back = st.columns(2)
        
        with col_reg:
            if st.button("Create Account", use_container_width=True):
                if not username or not password:
                    st.error("Username and password required")
                elif password != password_confirm:
                    st.error("Passwords do not match")
                elif register_user(username, password):
                    st.success("Account created successfully")
                    st.session_state.page = 'login'
                    st.rerun()
                else:
                    st.error("Username already exists")
        
        with col_back:
            if st.button("Back to Login", use_container_width=True):
                st.session_state.page = 'login'
                st.rerun()

def project_info_page():
    st.title("EGISF – Smart Governance Diagnostic")
    st.subheader(f"Welcome, {st.session_state.username}")
    
    if st.button("Logout", key="logout_project"):
        logout()
    
    st.markdown("---")
    st.header("Project Information")
    
    project_name = st.text_input("Project Name", value=st.session_state.project_info.get('name', ''))
    project_type = st.selectbox(
        "Project Type",
        ["Government", "Private", "Real Estate", "Infrastructure"],
        index=["Government", "Private", "Real Estate", "Infrastructure"].index(
            st.session_state.project_info.get('type', 'Government')
        ) if st.session_state.project_info.get('type') else 0
    )
    
    if st.button("Start Diagnostic", use_container_width=True):
        if project_name:
            st.session_state.project_info = {
                'name': project_name,
                'type': project_type
            }
            st.session_state.page = 'diagnostic'
            st.rerun()
        else:
            st.error("Project name required")
    
    st.markdown("---")
    st.subheader("Previous Assessments")
    assessments = get_user_assessments(st.session_state.username)
    if assessments:
        df = pd.DataFrame(assessments, columns=['ID', 'Project', 'Type', 'Score', 'Risk Level', 'Date'])
        st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.info("No previous assessments")

def diagnostic_page():
    st.title("EGISF – Smart Governance Diagnostic")
    st.subheader(f"Project: {st.session_state.project_info['name']}")
    
    if st.button("Logout", key="logout_diagnostic"):
        logout()
    
    st.markdown("---")
    
    questions = {
        "Governance & Decision-Making": [
            "Is there a single accountable decision-maker with real authority?",
            "Are strategic decisions documented with clear justification?",
            "How often are key project decisions reversed?",
            "Is there an independent oversight mechanism?",
            "Are non-technical influences affecting decisions?"
        ],
        "Financial Discipline": [
            "Is the budget linked to measurable outcomes?",
            "Are cost overruns analyzed by root cause?",
            "Is contingency planning proactive?",
            "Are financial decisions mostly proactive?",
            "Is value engineering systematic?"
        ],
        "Time & Delivery Control": [
            "Is the schedule based on realistic productivity data?",
            "Are delays addressed structurally?",
            "Is decision latency causing delays?",
            "Are contractors accountable for time?",
            "Is time treated as a strategic asset?"
        ],
        "Risk & Uncertainty Management": [
            "Is there an active risk register?",
            "Are risks quantified?",
            "Are early warning indicators monitored?",
            "Are mitigation responsibilities assigned?",
            "Are risks actively managed?"
        ],
        "Sustainability & Long-Term Value": [
            "Is sustainability embedded in decisions?",
            "Are long-term operating costs considered?",
            "Does the project create durable value?",
            "Is the project adaptable to future changes?",
            "If stopped today, would the value justify the cost?"
        ]
    }
    
    options = ["Strong", "Moderate", "Weak"]
    
    for section, section_questions in questions.items():
        st.header(section)
        for i, question in enumerate(section_questions, 1):
            key = f"{section}_{i}"
            response = st.radio(
                question,
                options,
                index=options.index(st.session_state.responses.get(key, "Strong")),
                key=key,
                horizontal=True
            )
            st.session_state.responses[key] = response
        st.markdown("---")
    
    if st.button("Calculate Results", use_container_width=True):
        if len(st.session_state.responses) == 25:
            st.session_state.page = 'results'
            st.rerun()
        else:
            st.error("Please answer all questions")
    
    if st.button("Back to Project Info"):
        st.session_state.page = 'project_info'
        st.rerun()

def results_page():
    st.title("EGISF – Smart Governance Diagnostic")
    st.subheader(f"Results: {st.session_state.project_info['name']}")
    
    if st.button("Logout", key="logout_results"):
        logout()
    
    st.markdown("---")
    
    scores = calculate_scores(st.session_state.responses)
    overall_score = scores['overall']
    risk_level = get_risk_level(overall_score)
    value_leakage = 100 - overall_score
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Overall Governance Score", f"{overall_score:.1f}/100")
    
    with col2:
        st.metric("Risk Level", risk_level)
    
    with col3:
        st.metric("Value Leakage", f"{value_leakage:.1f}%")
    
    st.markdown("---")
    
    st.header("Section Scores")
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric("Governance & Decision-Making", f"{scores['governance']:.1f}/100")
        st.metric("Financial Discipline", f"{scores['financial']:.1f}/100")
        st.metric("Time & Delivery Control", f"{scores['time']:.1f}/100")
    
    with col2:
        st.metric("Risk & Uncertainty Management", f"{scores['risk']:.1f}/100")
        st.metric("Sustainability & Long-Term Value", f"{scores['sustainability']:.1f}/100")
    
    st.markdown("---")
    
    st.header("Executive Diagnostic Insight")
    insight = generate_insight(scores, risk_level)
    st.markdown(insight)
    
    st.markdown("---")
    
    if st.button("Request Strategic Intervention", use_container_width=True):
        st.success("Strategic intervention request recorded")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("Save Assessment", use_container_width=True):
            save_assessment(
                st.session_state.username,
                st.session_state.project_info['name'],
                st.session_state.project_info['type'],
                overall_score,
                risk_level
            )
            st.success("Assessment saved")
    
    with col2:
        if st.button("New Assessment", use_container_width=True):
            st.session_state.project_info = {}
            st.session_state.responses = {}
            st.session_state.page = 'project_info'
            st.rerun()

# Main routing
if not st.session_state.logged_in:
    if st.session_state.page == 'register':
        register_page()
    else:
        login_page()
else:
    if st.session_state.page == 'project_info':
        project_info_page()
    elif st.session_state.page == 'diagnostic':
        diagnostic_page()
    elif st.session_state.page == 'results':
        results_page()