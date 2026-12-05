# Data Analyst Skill-Gap Analyzer

**Day 4 of #6Days6Skills6Creations (Innovation and Problem-Solving)**

Aspiring data analysts often don't know which skills to learn first. This project mines real job postings to find what employers ask for, then lets anyone check their own skills against that demand and see what to learn next.

🔗 **Live app:** https://data-analyst-skill-gap-analyzer.streamlit.app/

![Skill demand](output/skill_demand.png)

## The problem
Job descriptions are long and inconsistent. Students and career switchers can't easily tell which skills matter most, or how close they are to being job-ready.

## What it does
1. **Analyzes the job market.** Scans 1,671 Data Analyst job postings and counts how often each of 50 skills appears.
2. **Scores your profile.** You pick the skills you have and get a weighted match score against the top in-demand skills.
3. **Shows your gaps.** It lists the skills you're missing, ranked by demand, and suggests what to learn next.
4. **Matches a job description.** Paste any posting and see how well you fit that specific role.

## Key findings

| Rank | Skill | Share of postings |
|---|---|---|
| 1 | SQL | 65.5% |
| 2 | Communication | 63.2% |
| 3 | Reporting | 51.9% |
| 4 | Excel | 41.6% |
| 5 | Statistics | 40.3% |
| 6 | Python | 28.8% |
| 7 | Tableau | 28.6% |

- **SQL is the top technical skill.** It appears in 65.5% of postings, more than double Python (28.8%).
- **Soft skills rank high.** Communication is #2 at 63.2%, ahead of Excel, Statistics and Python.
- **Only 26.1%** of postings ask for both SQL and Python.
- **33.5%** mention Power BI or Tableau. In this dataset Tableau (28.6%) is mentioned about 2.4 times as often as Power BI (11.7%).
- **R (19.0%) and SAS (15.9%)** still appear in a meaningful share of postings.
- The average posting mentions **6.6 of the 50** skills tracked.

**Main takeaway:** a strong foundation of SQL, Excel, statistics and one BI tool, plus clear communication, covers most of what these postings ask for. Python and cloud tools come after that.

## How it works
| Step | File | What happens |
|---|---|---|
| 1 | `skills.py` | A dictionary of 50 skills, each with regex patterns, grouped into 7 categories |
| 2 | `analyze_jobs.py` | Cleans postings, removes duplicate descriptions, finds skills in each one, saves `output/skill_demand.csv` and a chart |
| 3 | `app.py` | Streamlit app that reads the demand table and calculates your match score |

**Match score logic**
- *Market tab:* weighted, so missing a skill that appears in 65% of postings costs more than missing one that appears in 3%.
- *Job description tab:* the share of the skills in that posting that you have.

## Tech stack
Python 3.12, Pandas, Regex, Matplotlib, Plotly, Streamlit

## What changed in v2 (Day 6)
- **Technical skills only toggle.** My Day 4 results showed Communication (63.2%) and Reporting (51.9%) near the top. These are broad words that often appear in generic posting text, so the toggle hides them by default. With it on, the top skills are SQL (65.5%), Excel (41.6%), Statistics (40.3%), Python (28.8%) and Tableau (28.6%).
- **Learning plan.** For your top 3 missing skills, the app gives a short practice hint and a tutorial search link.
- **CSV download** of your gap report.

## Limitations
- **Keyword matching, not understanding.** Broad terms are probably over-counted. "Communication", "Reporting" and "Statistics" can appear in generic company text rather than as required skills. Treat the scores as a guide, not a verdict.
- **Dataset scope.** The postings come from Glassdoor and are mostly US-based, so demand (for example Tableau vs Power BI) may differ in India or other markets.
- **Snapshot in time.** The data is not live, so newer tools may be under-represented.
- **Mention is not requirement.** A skill in a posting may be "preferred" rather than "required".
- The skill list is curated by me and doesn't cover every tool.

## Next steps
- Add a learning-path suggestion for each missing skill
- Refresh the data with newer postings and Indian-market roles
- Separate "required" from "preferred" skills
- Replace keyword matching with an NLP skill-extraction model

## Project structure
```
skill-gap-analyzer/
├── data/jobs.csv
├── output/
│   ├── skill_demand.csv
│   ├── skill_demand.png
│   └── insights.txt
├── skills.py
├── analyze_jobs.py
├── app.py
├── requirements.txt
└── .gitignore
```

## How to run
```
git clone https://github.com/K-KARTHIKRAJA/skill-gap-analyzer.git
cd skill-gap-analyzer
py -m pip install -r requirements.txt
py analyze_jobs.py
py -m streamlit run app.py
```

## Dataset
Data Analyst Jobs (Kaggle, scraped from Glassdoor).

## Author
**Karthikraja K**
- GitHub: [K-KARTHIKRAJA](https://github.com/K-KARTHIKRAJA)
- LinkedIn: (https://linkedin.com/in/karthikraja-k-data-analyst)

## Challenge progress
- Day 1: [AI Spam Message Detector](https://github.com/K-KARTHIKRAJA/AI-Spam-Message-Detector)
- Day 2: [Expense Tracker](https://expense-tracker-7.streamlit.app/)
- Day 3: [Telco Churn Analysis](https://github.com/K-KARTHIKRAJA/telco-churn-analysis)
- Day 4: Skill-Gap Analyzer (this project)
