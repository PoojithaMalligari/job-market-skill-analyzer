# Job Market Skill Analyzer

Scrapes / loads job postings, extracts skills, and shows which skills are in demand by role and location.

**Stack:** Python, Requests, BeautifulSoup, Pandas, Plotly, Streamlit

## Run
```
pip install -r requirements.txt
python make_sample_data.py        # synthetic data, just to test the dashboard
streamlit run dashboard.py
```
For real analysis: put a Kaggle jobs CSV at `data/jobs.csv` (columns: title, company, location, description)
or run `python scrape.py` (practice site) / adapt it for a site that allows scraping.

## Findings (fill from MY real data)
- Top 5 skills: _
- Skills most asked for Hyderabad vs Bangalore: _
- Dataset: _ postings from _

## Next steps
- Store in MySQL, schedule daily scraping, add salary analysis
