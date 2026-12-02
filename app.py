import streamlit as st
from groq import Groq

st.set_page_config (page_title = "AI_Interview_Assistant")
st.title("AI INTERVIEW ASSISTANT")
st.caption("Created by Madhangi")
role = st.selection("Job role",["Python developer","Java developer","Data Analyst","Full Stack Developer"])
                    
