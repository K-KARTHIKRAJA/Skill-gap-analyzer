"""Data Analyst Skill-Gap Analyzer, v2: Streamlit app."""

from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

from learning import hint_for, search_link
from skills import find_skills

st.set_page_config(page_title="Data Analyst Skill-Gap Analyzer", page_icon="🎯", layout="wide")

BLUE = "#2F80ED"
RED = "#EB5757"
HAVE = "You have it"
MISSING = "Missing"

# Broad words that often appear in generic job-posting text, not as real requirements.
BROAD_CATEGORY = "Soft Skills"
BROAD_SKILLS = {"Reporting"}

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Lato:wght@400;700;900&display=swap');
    html, body, .stApp, p, label, h1, h2, h3, h4, li, button { font-family: 'Lato', sans-serif; }
    h1, h2, h3 { font-weight: 900; }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data
def load_demand():
    path = Path("output") / "skill_demand.csv"
    return pd.read_csv(path) if path.exists() else None


demand = load_demand()
if demand is None:
    st.error("output/skill_demand.csv not found. Run analyze_jobs.py first.")
    st.stop()

total_postings = int(demand["total_postings"].iloc[0])
all_skills = demand["skill"].tolist()  # already sorted by demand

# ---------- SIDEBAR ----------
st.sidebar.header("Your profile")
default_skills = [s for s in ["Python", "Pandas", "Excel"] if s in all_skills]
my_skills = st.sidebar.multiselect("Skills you already have", all_skills, default=default_skills)
top_n = st.sidebar.slider("Compare against the top N in-demand skills", 5, 30, 15)
technical_only = st.sidebar.checkbox(
    "Technical skills only",
    value=True,
    help="Hides soft skills and the broad word 'Reporting', which are likely over-counted by keyword matching.",
)
st.sidebar.caption(f"Demand data comes from {total_postings:,} Data Analyst job postings.")

if technical_only:
    pool = demand[(demand["category"] != BROAD_CATEGORY) & (~demand["skill"].isin(BROAD_SKILLS))]
else:
    pool = demand

# ---------- HEADER ----------
st.title("🎯 Data Analyst Skill-Gap Analyzer")
st.write(
    "See how your skills match what employers ask for, and what to learn next. "
    "Pick your skills in the sidebar."
)


def show_gap(target, have, weighted, key):
    """Show score, chart, missing skills, learning plan and a CSV download."""
    target = target.copy()
    target["Status"] = target["skill"].apply(lambda s: HAVE if s in have else MISSING)
    have_mask = target["Status"] == HAVE

    if weighted:
        score = target.loc[have_mask, "percent"].sum() / max(target["percent"].sum(), 0.001) * 100
    else:
        score = have_mask.mean() * 100

    c1, c2, c3 = st.columns(3)
    c1.metric("Match score", f"{score:.0f}%")
    c2.metric("Skills covered", f"{int(have_mask.sum())} of {len(target)}")
    c3.metric("Skills to learn", int((~have_mask).sum()))

    fig = px.bar(
        target.sort_values("percent"),
        x="percent",
        y="skill",
        color="Status",
        orientation="h",
        text="percent",
        color_discrete_map={HAVE: BLUE, MISSING: RED},
        labels={"percent": "Share of job postings (%)", "skill": ""},
        height=max(350, 28 * len(target)),
    )
    fig.update_traces(texttemplate="%{x:.1f}%", textposition="outside")
    fig.update_layout(plot_bgcolor="white", legend_title_text="", margin=dict(l=0, r=0, t=10, b=0))
    st.plotly_chart(fig, key=key)

    missing = target[~have_mask].sort_values("percent", ascending=False)
    if missing.empty:
        st.success("You cover every skill on this list. Time to apply!")
        return

    st.subheader("Your learning plan")
    for row in missing.head(3).itertuples():
        st.markdown(
            f"**{row.skill}** ({row.percent}% of postings)  \n"
            f"{hint_for(row.skill, row.category)}  \n"
            f"[Find a tutorial]({search_link(row.skill)})"
        )

    report = missing[["skill", "category", "percent"]].rename(
        columns={"skill": "Skill", "category": "Category", "percent": "% of postings"}
    )
    st.dataframe(report, hide_index=True)
    st.download_button(
        "Download my gap report (CSV)",
        report.to_csv(index=False).encode("utf-8"),
        file_name="skill_gap_report.csv",
        mime="text/csv",
        key=f"download_{key}",
    )


tab1, tab2 = st.tabs(["Market demand", "Match a job description"])

with tab1:
    st.subheader(f"Your match against the top {top_n} skills")
    st.caption("The score is weighted: common skills count more than rare ones.")
    show_gap(pool.head(top_n), set(my_skills), weighted=True, key="market")

with tab2:
    st.subheader("Paste a job description")
    jd = st.text_area("Job description", height=220, placeholder="Paste a job description here...")
    if jd.strip():
        required = find_skills(jd)
        target = demand[demand["skill"].isin(required)]
        if technical_only:
            target = target[target["skill"].isin(pool["skill"])]
        if target.empty:
            st.warning("No known skills were found in this text.")
        else:
            st.caption(f"Found {len(target)} skills in this job description.")
            show_gap(target, set(my_skills), weighted=False, key="jd")
    else:
        st.write("Paste a job description above to see how well you match it.")

st.caption(
    "Skills are found by keyword matching, so a few mentions may be over- or under-counted. "
    "A mention is not always a requirement. Treat the scores as a guide, not a verdict."
)