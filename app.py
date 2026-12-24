import streamlit as st

from extractor import extract_resume
from matcher import extract_skills, skill_match
from semantic import semantic_similarity
from score import final_score, score_breakdown
from charts import ats_gauge, comparison_chart, pie_chart
from theme import apply_theme

from ui import (
    hero_section,
    metric_card,
    ats_score_card,
    ats_breakdown_card,
    matched_skills,
    missing_skills,
    semantic_card,
    resume_preview,
    recommendation_box,
    footer
)


# ================= PAGE CONFIG ================= #

st.set_page_config(
    page_title="AI Resume ATS Analyzer",
    page_icon="📄",
    layout="wide"
)

apply_theme()



# ================= HEADER ================= #

hero_section()


# ================= INPUT SECTION ================= #

st.markdown("---")

left, right = st.columns(2)


with left:

    resume_file = st.file_uploader(
        "📄 Upload Resume (PDF)",
        type=["pdf"]
    )


with right:

    jd_text = st.text_area(
        "💼 Paste Job Description",
        height=250
    )


# ================= ANALYSIS ================= #

if st.button(
    "🚀 Analyze Resume",
    use_container_width=True
):

    if resume_file is None:

        st.warning(
            "Please upload your resume."
        )

        st.stop()


    if jd_text.strip() == "":

        st.warning(
            "Please paste a Job Description."
        )

        st.stop()



    with st.spinner(
        "🤖 AI is analyzing your resume..."
    ):


        # Extract Resume Text

        resume_text = extract_resume(
            resume_file
        )


        # Extract Skills

        resume_skills = extract_skills(
            resume_text
        )

        jd_skills = extract_skills(
            jd_text
        )


        if len(jd_skills) == 0:

            st.error(
                "No skills detected from Job Description."
            )

            st.stop()



        # Skill Matching

        skill_score, matched, missing = skill_match(
            resume_skills,
            jd_skills
        )


        # Semantic Similarity

        semantic_score = semantic_similarity(
            resume_text,
            jd_text
        )


        # Final ATS Score

        ats_score = final_score(
            skill_score,
            semantic_score
        )

        breakdown = score_breakdown(
           skill_score,
           semantic_score
)



    # ================= DASHBOARD ================= #

    st.markdown("---")

    st.subheader(
        "📊 ATS Analysis Dashboard"
    )


    # ATS Score Card
# ATS Score Card

    ats_score_card(
      round(ats_score, 2)
)


# ATS Breakdown

    ats_breakdown_card(
      breakdown
)


    # Metrics Row

    m1, m2, m3, m4 = st.columns(4)


    with m1:

        metric_card(
            "Skill Match",
            f"{skill_score:.1f}%",
            "🎯"
        )


    with m2:

        metric_card(
            "Semantic Score",
            f"{semantic_score:.1f}%",
            "🧠"
        )


    with m3:

        metric_card(
            "Matched Skills",
            len(matched),
            "✅"
        )


    with m4:

        metric_card(
            "Missing Skills",
            len(missing),
            "⚠️"
        )



    # ================= CHARTS ================= #

    st.markdown("---")


    col1, col2 = st.columns(2)


    with col1:

        st.plotly_chart(
            ats_gauge(ats_score),
            use_container_width=True
        )


    with col2:

        st.plotly_chart(
            comparison_chart(
                skill_score,
                semantic_score
            ),
            use_container_width=True
        )


    st.plotly_chart(
        pie_chart(
            matched,
            missing
        ),
        use_container_width=True
    )



    # ================= SKILLS ================= #

    st.markdown("---")


    col1, col2 = st.columns(2)


    with col1:

        matched_skills(
            matched
        )


    with col2:

        missing_skills(
            missing
        )

    # ================= SEMANTIC ================= #

    st.markdown("---")

    semantic_card(
        round(
            semantic_score,
            2
        )
    )

    # ================= AI RECOMMENDATION ================= #

    if ats_score >= 85:

        recommendation = (
            "Excellent match! Your resume strongly aligns with this job role.\n\n"
            "Keep your resume updated and prepare for technical interviews."
        )

    elif ats_score >= 60:

        if missing:

            recommendation = (
                f"Good match! Your ATS score can be improved.\n\n"
                f"Missing Skills: {', '.join(skill.title() for skill in missing)}.\n\n"
                f"Add these skills to your resume if you have experience with them."
            )

        else:

            recommendation = (
                "Good match! Your resume aligns well with the job description."
            )

    else:

        recommendation = (
            f"Your resume needs improvement.\n\n"
            f"Missing Skills: {', '.join(skill.title() for skill in missing)}.\n\n"
            "Learn these skills and include relevant projects and certifications "
            "to improve your ATS score."
        )

    recommendation_box(recommendation)

    # ================= RESUME PREVIEW ================= #

    resume_preview(
        resume_text
    )



# ================= FOOTER ================= #

footer()
# st.markdown(
#     load_css(),
#     unsafe_allow_html=True
# )