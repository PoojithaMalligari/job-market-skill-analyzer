"""Run: streamlit run dashboard.py"""
import os
import pandas as pd
import plotly.express as px
import streamlit as st
from analyze import add_skill_columns, skill_counts

st.set_page_config(page_title="Job Market Skill Analyzer", layout="wide")
st.title("📊 Job Market Skill Analyzer")

path = "data/jobs.csv" if os.path.exists("data/jobs.csv") else "data/sample_jobs.csv"
up = st.sidebar.file_uploader("Upload jobs CSV (title, company, location, description)", type="csv")
df = pd.read_csv(up) if up else pd.read_csv(path)
if path.endswith("sample_jobs.csv") and not up:
    st.warning("Showing SYNTHETIC sample data. Add data/jobs.csv or upload a CSV for real analysis.")

df = add_skill_columns(df)
roles = ["All"] + sorted(df["title"].dropna().unique().tolist())
role = st.sidebar.selectbox("Role", roles)
cities = ["All"] + sorted(df["location"].dropna().unique().tolist())
city = st.sidebar.selectbox("Location", cities)
if role != "All":
    df = df[df["title"] == role]
if city != "All":
    df = df[df["location"] == city]

c1, c2 = st.columns(2)
c1.metric("Postings", len(df))
c2.metric("Unique companies", df["company"].nunique())

counts = skill_counts(df).head(15)
if counts.empty:
    st.info("No skills found for this selection.")
else:
    st.plotly_chart(px.bar(counts, x="postings", y="skills", orientation="h",
                           title="Top skills in demand").update_yaxes(autorange="reversed"),
                    use_container_width=True)
loc = df["location"].value_counts().head(10).reset_index()
loc.columns = ["location", "postings"]
st.plotly_chart(px.bar(loc, x="location", y="postings", title="Postings by location"),
                use_container_width=True)
st.dataframe(df[["title", "company", "location"]].head(50))
