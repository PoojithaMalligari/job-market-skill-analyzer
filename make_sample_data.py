"""Creates data/sample_jobs.csv with SYNTHETIC postings so the dashboard runs immediately.
This is fake data for testing only - do NOT quote numbers from it on your resume."""
import random
import pandas as pd
from skills import SKILLS

random.seed(1)
roles = {
    "Data Analyst": ["sql", "excel", "power bi", "tableau", "python", "pandas", "statistics"],
    "ML Engineer": ["python", "machine learning", "pytorch", "tensorflow", "docker", "aws", "scikit-learn"],
    "Python Developer": ["python", "fastapi", "flask", "django", "sql", "git", "rest api"],
    "GenAI Engineer": ["python", "llm", "rag", "langchain", "nlp", "fastapi", "docker"],
}
cities = ["Hyderabad", "Bangalore", "Pune", "Chennai", "Mumbai"]
rows = []
for _ in range(300):
    role = random.choice(list(roles))
    sk = random.sample(roles[role], 4) + random.sample(SKILLS, 2)
    rows.append({"title": role, "company": f"Company {random.randint(1, 40)}",
                 "location": random.choice(cities),
                 "description": f"We need a {role} with skills in " + ", ".join(sk) + "."})
pd.DataFrame(rows).to_csv("data/sample_jobs.csv", index=False)
print("saved data/sample_jobs.csv")
