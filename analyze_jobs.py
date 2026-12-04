"""
Data Analyst Skill-Gap Analyzer, step 1: job market analysis
Day 4 of #6Days6Skills6Creations
Job postings -> skills found in each description -> demand table + chart + insights
"""

from collections import Counter
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from skills import SKILLS, find_skills

# ---------- 1. SETTINGS ----------
DATA_FILE = Path("data") / "jobs.csv"
OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)
ROLE_KEYWORD = "data analyst"

BLUE = "#2F80ED"
RED = "#EB5757"
DARK = "#333333"
plt.rcParams["text.color"] = DARK
plt.rcParams["axes.labelcolor"] = DARK
plt.rcParams["xtick.color"] = DARK
plt.rcParams["ytick.color"] = DARK

# ---------- 2. LOAD DATA ----------
try:
    df = pd.read_csv(DATA_FILE)
except UnicodeDecodeError:
    df = pd.read_csv(DATA_FILE, encoding="latin-1")
print(f"Loaded {len(df):,} rows")
print("Columns:", list(df.columns))


def find_column(keyword):
    """Find the first column whose name contains the keyword."""
    for col in df.columns:
        if keyword in col.lower():
            return col
    raise SystemExit(f"No column contains '{keyword}'. Columns are: {list(df.columns)}")


title_col = find_column("title")
desc_col = find_column("description")
print(f"Using title column: '{title_col}' and description column: '{desc_col}'")

# ---------- 3. CLEAN DATA ----------
df = df.dropna(subset=[desc_col]).copy()
before = len(df)
df = df.drop_duplicates(subset=desc_col)
print(f"Removed {before - len(df)} duplicate descriptions")

is_role = df[title_col].astype(str).str.lower().str.contains(ROLE_KEYWORD)
if is_role.sum() >= 100:
    df = df[is_role]
    print(f"Kept {len(df):,} postings with '{ROLE_KEYWORD}' in the title")
else:
    print(f"Few titles contain '{ROLE_KEYWORD}', so using all {len(df):,} postings")

total = len(df)

# ---------- 4. FIND SKILLS IN EVERY POSTING ----------
found = df[desc_col].astype(str).apply(find_skills)
counts = Counter(skill for skills in found for skill in skills)

demand = pd.DataFrame(
    {
        "skill": list(SKILLS),
        "category": [SKILLS[s][0] for s in SKILLS],
        "postings": [counts[s] for s in SKILLS],
    }
)
demand["percent"] = (demand["postings"] / total * 100).round(1)
demand["total_postings"] = total
demand = demand.sort_values("percent", ascending=False).reset_index(drop=True)
demand.to_csv(OUTPUT_DIR / "skill_demand.csv", index=False)

print(f"\n--- TOP 15 SKILLS (share of {total:,} postings) ---")
print(demand.head(15)[["skill", "category", "percent"]].to_string(index=False))

print("\n--- DEMAND BY CATEGORY (average % of the skills in each) ---")
print(demand.groupby("category")["percent"].mean().round(1).sort_values(ascending=False).to_string())

# ---------- 5. CHART ----------
top = demand.head(15).iloc[::-1]
top3 = set(demand.head(3)["skill"])
colors = [RED if s in top3 else BLUE for s in top["skill"]]

fig, ax = plt.subplots(figsize=(10, 7))
bars = ax.barh(top["skill"], top["percent"], color=colors)
ax.bar_label(bars, fmt="%.1f%%", padding=3, fontsize=9)
ax.set_xlim(0, top["percent"].max() * 1.15)
ax.set_xlabel("Share of job postings mentioning the skill (%)")
ax.set_title(
    f"Top 15 skills in {total:,} Data Analyst job postings",
    loc="left", fontweight="bold", fontsize=13,
)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
chart_path = OUTPUT_DIR / "skill_demand.png"
fig.savefig(chart_path, dpi=150, bbox_inches="tight")
print(f"\nChart saved to {chart_path}")

# ---------- 6. INSIGHTS ----------
both = found.apply(lambda s: {"SQL", "Python"} <= s).mean() * 100
any_bi = found.apply(lambda s: bool({"Power BI", "Tableau"} & s)).mean() * 100
avg_skills = found.apply(len).mean()
top5 = demand.head(5)

insights = [
    f"1. Top 5 skills: " + ", ".join(f"{r.skill} ({r.percent}%)" for r in top5.itertuples()) + ".",
    f"2. {both:.1f}% of postings ask for both SQL and Python.",
    f"3. {any_bi:.1f}% of postings mention Power BI or Tableau.",
    f"4. The average posting mentions {avg_skills:.1f} of the {len(SKILLS)} skills tracked.",
]
print("\n--- KEY INSIGHTS ---")
for line in insights:
    print(line)
(OUTPUT_DIR / "insights.txt").write_text("\n".join(insights), encoding="utf-8")
print(f"Insights saved to {OUTPUT_DIR / 'insights.txt'}")

plt.show()