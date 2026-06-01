import streamlit as st
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from recommender import recommend_careers
from explainer import explain_recommendations

st.set_page_config(
    page_title="AI Career Recommender",
    page_icon="🎯",
    layout="wide"
)

st.title("🎯 AI-Powered Career Recommendation System")
st.markdown("Tell us about yourself and we'll recommend the best career paths for you.")
st.divider()

with st.form("career_form"):
    col1, col2 = st.columns(2)

    with col1:
        interests = st.text_area(
            "What are your interests and passions?",
            placeholder="e.g. I love solving puzzles, working with people, building things...",
            height=120
        )
        skills = st.text_area(
            "What are your skills and strengths?",
            placeholder="e.g. I am good at mathematics, communication, coding...",
            height=120
        )

    with col2:
        education = st.text_area(
            "What is your academic background?",
            placeholder="e.g. I studied biology in secondary school, I have a degree in economics...",
            height=120
        )
        goals = st.text_area(
            "What are your career goals and aspirations?",
            placeholder="e.g. I want to help people, make an impact, lead a team, work remotely...",
            height=120
        )

    additional = st.text_input(
        "Anything else you'd like us to know? (optional)",
        placeholder="e.g. I prefer indoor work, I enjoy travelling, I like creative freedom..."
    )

    api_key = st.text_input(
        "Enter your Anthropic API Key (for AI explanations)",
        type="password",
        placeholder="sk-ant-..."
    )

    top_n = st.slider("How many career recommendations do you want?", 1, 10, 5)
    submitted = st.form_submit_button("🔍 Find My Career Match", use_container_width=True)

if submitted:
    if not any([interests, skills, education, goals]):
        st.error("Please fill in at least one field before submitting.")
    else:
        user_data = {
            'interests': interests,
            'skills': skills,
            'education': education,
            'goals': goals,
            'additional': additional
        }

        with st.spinner("Analysing your profile and finding matches..."):
            recommendations = recommend_careers(user_data, top_n=top_n)

        if api_key:
            os.environ["ANTHROPIC_API_KEY"] = api_key
            with st.spinner("Generating personalised AI explanations..."):
                recommendations = explain_recommendations(user_data, recommendations)

        st.success(f"✅ Found your top {len(recommendations)} career matches!")
        st.divider()

        for i, career in enumerate(recommendations, 1):
            score = career['match_score']
            color = "🟢" if score >= 60 else "🟡" if score >= 40 else "🔴"

            with st.expander(f"{color} #{i} — {career['title']}   |   Match Score: {score}%", expanded=i <= 3):
                col1, col2 = st.columns([2, 1])

                with col1:
                    st.markdown("**About this career:**")
                    st.write(career['description'])

                    if 'explanation' in career:
                        st.markdown("**Why this suits you:**")
                        st.info(career['explanation'])

                with col2:
                    st.markdown("**Key Skills Required:**")
                    for skill in career['skills']:
                        st.markdown(f"- {skill}")

                    st.markdown("**Relevant Education:**")
                    for edu in career['education']:
                        st.markdown(f"- {edu}")

                st.progress(score / 100)