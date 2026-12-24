import plotly.graph_objects as go
import plotly.express as px
import pandas as pd


def ats_gauge(score):

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        title={"text": "ATS Match Score"},
        gauge={
            "axis": {"range": [0, 100]},
            "bar": {"color": "#2563EB"},
            "steps": [
                {"range": [0, 40], "color": "#FECACA"},
                {"range": [40, 70], "color": "#FEF3C7"},
                {"range": [70, 100], "color": "#BBF7D0"}
            ]
        }
    ))

    fig.update_layout(height=350)

    return fig


def comparison_chart(skill_score, semantic_score):

    df = pd.DataFrame({
        "Metric": [
            "Skill Match",
            "Semantic Similarity"
        ],
        "Score": [
            skill_score,
            semantic_score
        ]
    })

    fig = px.bar(
        df,
        x="Metric",
        y="Score",
        text="Score",
        color="Metric"
    )

    fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside")

    fig.update_layout(
        height=350,
        showlegend=False
    )

    return fig


def pie_chart(matched, missing):

    fig = px.pie(
        values=[len(matched), len(missing)],
        names=["Matched", "Missing"],
        hole=0.55
    )

    fig.update_layout(height=350)

    return fig