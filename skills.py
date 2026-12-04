"""Skill dictionary and skill finder, shared by analyze_jobs.py and app.py."""

import re

# skill name: (category, [regex patterns])
SKILLS = {
    # Programming and databases
    "SQL": ("Programming & Databases", [r"\bsql\b", r"\bmysql\b", r"\bpostgres(?:ql)?\b", r"\bpl/?sql\b"]),
    "Python": ("Programming & Databases", [r"\bpython\b"]),
    "R": ("Programming & Databases", [r"(?<![A-Za-z0-9&(])R(?![A-Za-z0-9&)])"]),
    "SAS": ("Programming & Databases", [r"\bsas\b"]),
    "VBA": ("Programming & Databases", [r"\bvba\b", r"\bmacros?\b"]),
    "NoSQL": ("Programming & Databases", [r"\bnosql\b", r"\bmongodb\b"]),
    # Spreadsheets
    "Excel": ("Spreadsheets", [r"(?<!\bto )\bexcel\b(?! in\b| at\b| under\b)"]),
    "Google Sheets": ("Spreadsheets", [r"\bgoogle sheets?\b"]),
    # BI and visualization
    "Tableau": ("BI & Visualization", [r"\btableau\b"]),
    "Power BI": ("BI & Visualization", [r"\bpower\s?-?bi\b"]),
    "Looker": ("BI & Visualization", [r"\blooker\b"]),
    "Qlik": ("BI & Visualization", [r"\bqlik(?:view|sense)?\b"]),
    "Data Visualization": ("BI & Visualization", [r"\bvisuali[sz]ations?\b"]),
    "Dashboards": ("BI & Visualization", [r"\bdashboards?\b"]),
    "Reporting": ("BI & Visualization", [r"\breporting\b"]),
    "Business Intelligence": ("BI & Visualization", [r"\bbusiness intelligence\b"]),
    "KPIs": ("BI & Visualization", [r"\bkpis?\b"]),
    # Data engineering and cloud
    "ETL": ("Data Engineering & Cloud", [r"\betl\b", r"\belt\b"]),
    "Data Warehousing": ("Data Engineering & Cloud", [r"\bdata warehous\w*", r"\bwarehousing\b"]),
    "Data Modeling": ("Data Engineering & Cloud", [r"\bdata model(?:l)?ing\b"]),
    "Snowflake": ("Data Engineering & Cloud", [r"\bsnowflake\b"]),
    "BigQuery": ("Data Engineering & Cloud", [r"\bbig\s?query\b"]),
    "Redshift": ("Data Engineering & Cloud", [r"\bredshift\b"]),
    "Databricks": ("Data Engineering & Cloud", [r"\bdatabricks\b"]),
    "Spark": ("Data Engineering & Cloud", [r"\b(?:py)?spark\b"]),
    "Hadoop": ("Data Engineering & Cloud", [r"\bhadoop\b"]),
    "Airflow": ("Data Engineering & Cloud", [r"\bairflow\b"]),
    "AWS": ("Data Engineering & Cloud", [r"\baws\b", r"\bamazon web services\b"]),
    "Azure": ("Data Engineering & Cloud", [r"\bazure\b"]),
    "GCP": ("Data Engineering & Cloud", [r"\bgcp\b", r"\bgoogle cloud\b"]),
    # Statistics and machine learning
    "Statistics": ("Statistics & ML", [r"\bstatistic(?:s|al)?\b"]),
    "A/B Testing": ("Statistics & ML", [r"\ba/b test\w*", r"\bab test\w*", r"\bexperimentation\b"]),
    "Forecasting": ("Statistics & ML", [r"\bforecast\w*"]),
    "Predictive Modeling": ("Statistics & ML", [r"\bpredictive\b"]),
    "Machine Learning": ("Statistics & ML", [r"\bmachine learning\b"]),
    "Pandas": ("Statistics & ML", [r"\bpandas\b"]),
    "NumPy": ("Statistics & ML", [r"\bnumpy\b"]),
    "Scikit-learn": ("Statistics & ML", [r"\bscikit[- ]?learn\b", r"\bsklearn\b"]),
    "Data Cleaning": ("Statistics & ML", [r"\bdata (?:cleaning|cleansing|wrangling|preparation|prep)\b"]),
    "SPSS": ("Statistics & ML", [r"\bspss\b"]),
    # Tools and practices
    "Git": ("Tools & Practices", [r"\bgit(?:hub)?\b"]),
    "Jira": ("Tools & Practices", [r"\bjira\b"]),
    "Agile": ("Tools & Practices", [r"\bagile\b", r"\bscrum\b"]),
    "Google Analytics": ("Tools & Practices", [r"\bgoogle analytics\b", r"\bga4\b"]),
    "Alteryx": ("Tools & Practices", [r"\balteryx\b"]),
    # Soft skills
    "Communication": ("Soft Skills", [r"\bcommunicat\w*"]),
    "Problem Solving": ("Soft Skills", [r"\bproblem[- ]solving\b"]),
    "Stakeholder Management": ("Soft Skills", [r"\bstakeholders?\b"]),
    "Storytelling": ("Soft Skills", [r"\bstory[- ]?telling\b"]),
    "Attention to Detail": ("Soft Skills", [r"\battention to detail\b", r"\bdetail[- ]oriented\b"]),
}

# "R" is case-sensitive (otherwise every letter r would match); everything else ignores case.
COMPILED = {
    name: re.compile("|".join(patterns), 0 if name == "R" else re.IGNORECASE)
    for name, (_, patterns) in SKILLS.items()
}


def find_skills(text):
    """Return the set of skill names mentioned in a piece of text."""
    text = str(text)
    return {name for name, pattern in COMPILED.items() if pattern.search(text)}