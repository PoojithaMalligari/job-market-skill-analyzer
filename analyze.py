import re
import pandas as pd
from skills import SKILLS


def has_skill(text: str, skill: str) -> bool:
    # word-boundary match so "r" / "java" don't match inside other words
    return re.search(r"(?<![a-z0-9])" + re.escape(skill) + r"(?![a-z0-9])", text) is not None


def add_skill_columns(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    text = (df["title"].fillna("") + " " + df["description"].fillna("")).str.lower()
    df["skills"] = text.apply(lambda t: [s for s in SKILLS if has_skill(t, s)])
    return df


def skill_counts(df: pd.DataFrame) -> pd.DataFrame:
    s = df.explode("skills").dropna(subset=["skills"])
    return s.groupby("skills").size().sort_values(ascending=False).reset_index(name="postings")
