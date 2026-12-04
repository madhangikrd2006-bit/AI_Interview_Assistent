

import streamlit as st
from groq import Groq

st.set_page_config(page_title="AI_Interview_Assistant")

st.title("AI INTERVIEW ASSISTANT")
st.caption("Created by Madhangi")

# 1. Job role dropdown
role = st.selectbox(
    "Job role",
    ["Python developer", "Java developer", "Data Analyst", "Full Stack Developer"]
)

# 2. Difficulty dropdown
difficulty = st.selectbox(
    "Difficulty",
    ["Beginner", "Intermediate", "Advanced"]
)

# 3. Sidebar with expandable sections

with st.sidebar:

    st.title("My Portfolio")

    with st.expander("Tab 1 - My Profile", expanded=False):
        st.write("**Name:** Madhangi")
        st.write("**Year:** 2nd Year")
        st.write("**College:** Sethu Institute of Technology")

        st.write("**Self Introduction:**")
        st.write(
            "I am a second-year B.Tech Artificial Intelligence "
            "and Data Science student interested in Python, "
            "Artificial Intelligence and Machine Learning. "
            "I enjoy developing innovative projects and "
            "improving my technical skills."
        )

    with st.expander("Tab 2 - Project Description", expanded=False):
        st.write("**AI Interview Assistant**")

        st.write(
            "This project is an AI-powered interview assistant "
            "developed using Python, Streamlit and Groq API. "
            "It generates technical interview questions based "
            "on the selected job role and difficulty level."
        )

# 4. API connection
key = st.secrets["groq_api_key"]
client = Groq(api_key=key)

# 5. Model selection using radio button
model_choice = st.radio(
    "Select AI Model",
    [
        "OpenAI GPT-OSS 120B",
        "OpenAI GPT-OSS 20B",
        "Qwen 3.8 27B"
    ]
)

# Map model names to Groq model IDs
model_options = {
    "OpenAI GPT-OSS 120B": "openai/gpt-oss-120b",
    "OpenAI GPT-OSS 20B": "openai/gpt-oss-20b",
    "Qwen 3.8 27B": "qwen/qwen3.8-27b"
}

selected_model = model_options[model_choice]

# 6. Prompt generation
prompt = (
    f"Generate 5 technical interview questions for the role of {role}. "
    f"The difficulty level should be {difficulty}. "
    f"Arrange the questions according to the selected difficulty level."
)

# 7. Generate response with spinner
if st.button("Generate response"):

    with st.spinner("Generating interview questions... Please wait"):

        response = client.chat.completions.create(
            model=selected_model,
            messages=[
                {
                    "role": "system",
                    "content": "You are a technical interviewer with 10 years of experience."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.7
        )

        output = response.choices[0].message.content

    st.subheader("Generated Interview Questions")
    st.write(output)
