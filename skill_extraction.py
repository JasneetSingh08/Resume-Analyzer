import pandas as pd
from collections import Counter
import ast
import os

def extract_skills_frequency(filepath="data/processed_jobs.csv"):
    try:
        df = pd.read_csv(filepath)
    except FileNotFoundError:
        print(f"File not found: {filepath}")
        return None
    
    all_skills = []
    
    for skills_str in df['Skills']:
        if pd.notnull(skills_str) and isinstance(skills_str, str):
            # Skills are already lowercase from preprocessing
            skills_list = [s.strip() for s in skills_str.split(',') if s.strip()]
            all_skills.extend(skills_list)
            
    skill_counts = Counter(all_skills)
    skill_df = pd.DataFrame(skill_counts.items(), columns=['Skill', 'Frequency'])
    skill_df = skill_df.sort_values(by='Frequency', ascending=False)
    
    os.makedirs("data", exist_ok=True)
    skill_df.to_csv("data/skill_frequency.csv", index=False)
    print("Skill frequency extracted and saved to data/skill_frequency.csv")
    return skill_df

if __name__ == "__main__":
    extract_skills_frequency()
