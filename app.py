import streamlit as st
from chatbot import CareerAdvisorBot
from pypdf import PdfReader
from datetime import datetime


# PAGE CONFIG

st.set_page_config(
    page_title="AI Career Advisor",
    page_icon="🤖",
    layout="wide"
)

# SESSION STATE

if "bot" not in st.session_state:
    st.session_state.bot = CareerAdvisorBot()

if "messages" not in st.session_state:
    st.session_state.messages = []
    
# SIDEBAR

with st.sidebar:

    st.title("⚙️ AI Career Advisor")

    st.markdown("---")

    feature = st.selectbox(
        "Select Feature",
        [
            "Career Guidance",
            "Resume Review",
            "Skill Gap Analysis",
            "Learning Roadmap",
            "Interview Preparation"
        ]
    )

    st.markdown("---")

    if st.button("🗑️ Clear Chat"):

        st.session_state.messages = []
        st.session_state.bot = CareerAdvisorBot()

        st.rerun()

    st.markdown("---")

    st.info("""
### Features

✅ Career Planning

✅ Resume Analysis

✅ ATS Score

✅ Skill Gap Analysis

✅ Learning Roadmaps

✅ Interview Preparation

✅ Multi-turn Chat
""")

# MAIN UI

st.title("🤖 AI Career Advisor Chatbot")

st.markdown("""
Welcome to your personal AI Career Mentor.

### I can help with:

- Career Guidance
- Resume Building
- AI / ML Roadmaps
- Interview Preparation
- Skill Development
- Data Science Careers
""")

st.divider()

# QUICK ACTIONS

col1, col2, col3, col4 = st.columns(4)

with col1:

    if st.button("📄 Resume Tips"):

        response = st.session_state.bot.get_response(
            "Give professional resume building tips."
        )

        st.write(response)

with col2:

    if st.button("🎯 Career Path"):

        response = st.session_state.bot.get_response(
            "Suggest AI and Data Science career paths."
        )

        st.write(response)

with col3:

    if st.button("🧠 Interview Questions"):

        response = st.session_state.bot.get_response(
            "Generate AI Engineer interview questions."
        )

        st.write(response)

with col4:

    if st.button("🚀 AI Roadmap"):

        response = st.session_state.bot.get_response(
            "Create AI Engineer roadmap."
        )

        st.write(response)

# RESUME REVIEW

if feature == "Resume Review":

    uploaded_resume = st.file_uploader(
        "Upload Resume",
        type=["pdf"]
    )

    target_role = st.text_input(
        "Target Role",
        placeholder="AI Researcher"
    )

    if uploaded_resume:

        st.success("Resume uploaded successfully")

        if st.button("Analyze Resume"):

            reader = PdfReader(uploaded_resume)

            resume_text = ""

            for page in reader.pages:

                text = page.extract_text()

                if text:
                    resume_text += text

            prompt = f"""
You are an ATS Resume Reviewer.

Target Role:
{target_role}

Resume:
{resume_text}

Provide:

1. ATS Score (/100)
2. Resume Strengths
3. Missing Skills
4. Keyword Analysis
5. Project Feedback
6. Resume Improvements
7. Recommended Certifications
8. Interview Questions

Give detailed analysis.
"""

            with st.spinner("Analyzing Resume..."):

                response = st.session_state.bot.get_response(
                    prompt
                )

                st.markdown(response)

# SKILL GAP ANALYSIS

elif feature == "Skill Gap Analysis":

    current_skills = st.text_area(
        "Current Skills"
    )

    target_role = st.text_input(
        "Target Role"
    )

    if st.button("Analyze Skill Gap"):

        prompt = f"""
Current Skills:
{current_skills}

Target Role:
{target_role}

Provide:

1. Missing Skills
2. Learning Plan
3. Recommended Projects
4. Certifications
5. Timeline
"""

        response = st.session_state.bot.get_response(
            prompt
        )

        st.markdown(response)

# LEARNING ROADMAP

elif feature == "Learning Roadmap":

    role = st.text_input(
        "Target Role"
    )

    if st.button("Generate Roadmap"):

        prompt = f"""
Create a complete roadmap for:

{role}

Include:

1. Skills
2. Projects
3. Certifications
4. Timeline
5. Resources
"""

        response = st.session_state.bot.get_response(
            prompt
        )

        st.markdown(response)

# INTERVIEW PREP

elif feature == "Interview Preparation":

    role = st.text_input(
        "Role"
    )

    if st.button("Generate Questions"):

        prompt = f"""
Generate:

- HR Questions
- Technical Questions
- Coding Questions

for {role}
"""

        response = st.session_state.bot.get_response(
            prompt
        )

        st.markdown(response)

# CHAT HISTORY

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):

        st.markdown(
            msg["content"]
        )

# CHAT INPUT

user_input = st.chat_input(
    "Ask anything about your career..."
)

if user_input:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    with st.chat_message("user"):

        st.markdown(user_input)

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            response = st.session_state.bot.get_response(
                user_input
            )

            st.markdown(response)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )

# DOWNLOAD CHAT

if st.session_state.messages:

    chat_text = ""

    for msg in st.session_state.messages:

        chat_text += (
            f"{msg['role']}:\n"
            f"{msg['content']}\n\n"
        )

    st.download_button(
        label="📥 Download Chat",
        data=chat_text,
        file_name=f"career_chat_{datetime.now().date()}.txt",
        mime="text/plain"
    )