import streamlit as st


# =====================================
# HERO HEADER
# =====================================

def hero_section():

    st.title(
        "🤖 AI Resume Job Match Analyzer"
    )

    st.write(
        "Analyze your resume with AI and discover "
        "skill gaps, ATS compatibility and career improvements."
    )



# =====================================
# ATS SCORE CARD
# =====================================

def ats_score_card(score):

    st.subheader(
        "🎯 ATS Compatibility Score"
    )

    st.metric(
        "Resume Match Score",
        f"{score:.2f}%"
    )

    st.caption(
        "Overall resume-job match probability"
    )



# =====================================
# ATS BREAKDOWN CARD
# =====================================

def ats_breakdown_card(breakdown):

    st.subheader(
        "📌 ATS Score Breakdown"
    )


    col1, col2 = st.columns(2)


    with col1:

        st.metric(
            "🎯 Skill Match Score",
            f"{float(breakdown['skill_score']):.2f}%"
        )

        st.progress(
            int(breakdown['skill_score'])
        )

        st.caption(
            f"ATS Contribution: "
            f"{float(breakdown['skill_contribution']):.2f}%"
        )


    with col2:

        st.metric(
            "🧠 Semantic Similarity Score",
            f"{float(breakdown['semantic_score']):.2f}%"
        )

        st.progress(
            int(breakdown['semantic_score'])
        )

        st.caption(
            f"ATS Contribution: "
            f"{float(breakdown['semantic_contribution']):.2f}%"
        )



# =====================================
# METRIC CARD
# =====================================

def metric_card(title, value, icon="📊"):

    st.metric(
        label=f"{icon} {title}",
        value=value
    )



# =====================================
# MATCHED SKILLS
# =====================================

def matched_skills(skills):

    st.subheader(
        "✅ Matched Skills"
    )


    if not skills:

        st.info(
            "No matching skills found."
        )

        return


    for skill in skills:

        st.success(
            skill.title()
        )



# =====================================
# MISSING SKILLS
# =====================================

def missing_skills(skills):

    st.subheader(
        "❌ Missing Skills"
    )


    if not skills:

        st.success(
            "Excellent! No important skills missing."
        )

        return


    for skill in skills:

        st.error(
            skill.title()
        )



# =====================================
# SEMANTIC SCORE
# =====================================

def semantic_card(score):

    st.subheader(
        "🧠 Semantic Similarity Score"
    )


    st.metric(
        "AI Resume Understanding",
        f"{score:.2f}%"
    )



# =====================================
# AI RECOMMENDATION
# =====================================

def recommendation_box(message):

    st.subheader(
        "🤖 AI Career Recommendation"
    )


    st.info(
        message
    )



# =====================================
# RESUME PREVIEW
# =====================================

def resume_preview(text):

    with st.expander(
        "📄 Resume Preview"
    ):

        st.text_area(
            "Extracted Resume Content",
            text,
            height=300
        )



# =====================================
# FOOTER
# =====================================

def footer():

    st.divider()

    st.caption(
        "🚀 Built with Python | Streamlit | NLP | Machine Learning"
    )