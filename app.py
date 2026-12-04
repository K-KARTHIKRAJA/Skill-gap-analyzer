"""Data Analyst Skill-Gap Analyzer: Streamlit app."""

from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

from skills import find_skills

st.set_page_config(page_title="Data Analyst Skill-Gap Analyzer", page_icon="🎯", layout="wide")

BLUE = "#2F80ED"
RED = "#EB5757"
HAVE = "You have it"
MISSING = "Missing"

# Flat look with Lato font (same style as Day 2)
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
top_n = st.sidebar.slider("Compare against the top N in-demand skills", 10, 30, 20)
st.sidebar.caption(f"Demand data comes from {total_postings:,} Data Analyst job postings.")

# ---------- HEADER ----------
st.title("🎯 Data Analyst Skill-Gap Analyzer")
st.write(
    "See how your skills match what employers ask for, and what to learn next. "
    "Pick your skills in the sidebar."
)


def show_gap(target, have, weighted, key):
    """Show score, chart and missing skills for a list of target skills."""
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
    else:
        st.info("Learn next: **" + ", ".join(missing["skill"].head(3)) + "**")
        st.dataframe(
            missing[["skill", "category", "percent"]].rename(
                columns={"skill": "Skill", "category": "Category", "percent": "% of postings"}
            ),
            hide_index=True,
        )


tab1, tab2 = st.tabs(["Market demand", "Match a job description"])

with tab1:
    st.subheader(f"Your match against the top {top_n} skills")
    st.caption("The score is weighted: common skills count more than rare ones.")
    show_gap(demand.head(top_n), set(my_skills), weighted=True, key="market")

with tab2:
    st.subheader("Paste a job description")
    jd = st.text_area("Job description", height=220, placeholder="Paste a job description here...")
    if jd.strip():
        required = find_skills(jd)
        if not required:
            st.warning("No known skills were found in this text.")
        else:
            st.caption(f"Found {len(required)} skills in this job description.")
            show_gap(demand[demand["skill"].isin(required)], set(my_skills), weighted=False, key="jd")
    else:
        st.write("Paste a job description above to see how well you match it.")

st.caption(
    "Skills are found by keyword matching, so a few mentions may be over- or under-counted. "
    "Treat the scores as a guide, not a verdict."
)