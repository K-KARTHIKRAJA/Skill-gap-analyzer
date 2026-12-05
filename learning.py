"""Short learning hints for each skill, plus a fallback per category."""

from urllib.parse import quote_plus

HINTS = {
    "SQL": "Practise JOINs, GROUP BY and window functions on a free dataset.",
    "Excel": "Learn pivot tables, XLOOKUP and basic charts, then build one dashboard.",
    "Python": "Focus on Pandas for cleaning and analysis, then Matplotlib or Plotly.",
    "R": "Learn dplyr and ggplot2 for data wrangling and charts.",
    "Tableau": "Build 3 dashboards from public data and publish them on Tableau Public.",
    "Power BI": "Learn DAX basics and build one report with filters and KPIs.",
    "Statistics": "Cover distributions, hypothesis tests and confidence intervals.",
    "Data Visualization": "Practise choosing the right chart and cutting clutter.",
    "Dashboards": "Build a dashboard with 4 to 6 charts and clear filters.",
    "ETL": "Write a small pipeline that extracts, cleans and loads data into a database.",
    "A/B Testing": "Learn sample size, p-values and how to read test results.",
    "Machine Learning": "Start with scikit-learn regression and classification.",
    "Git": "Learn commit, branch, push and pull, then keep every project on GitHub.",
}

CATEGORY_HINTS = {
    "Programming & Databases": "Do a small project that uses it on a real dataset.",
    "Spreadsheets": "Rebuild one of your analyses in a spreadsheet.",
    "BI & Visualization": "Recreate one public dashboard to learn the tool.",
    "Data Engineering & Cloud": "Use the free tier to run one small end-to-end task.",
    "Statistics & ML": "Follow one tutorial, then apply it to your own data.",
    "Tools & Practices": "Add it to your next project's workflow.",
    "Soft Skills": "Show it in your README: explain your findings in plain language.",
}


def hint_for(skill, category):
    return HINTS.get(skill) or CATEGORY_HINTS.get(category, "Follow one tutorial, then build a mini project.")


def search_link(skill):
    query = quote_plus(f"{skill} tutorial for data analysts")
    return f"https://www.youtube.com/results?search_query={query}"