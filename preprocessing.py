import pandas as pd
import numpy as np

def load_and_clean_data(filepath="data/job_postings.csv"):
    try:
        df = pd.read_csv(filepath)
    except FileNotFoundError:
        print(f"File not found: {filepath}")
        return None
    
    # Handle missing values
    df.fillna("Unknown", inplace=True)
    
    # Convert salary to numeric if it's not already (it should be generated as numeric, but just in case)
    df['Salary (INR)'] = pd.to_numeric(df['Salary (INR)'], errors='coerce')
    df['Salary (INR)'].fillna(df['Salary (INR)'].median(), inplace=True)
    
    # Normalize skill names (lowercase, strip whitespace)
    if 'Skills' in df.columns:
        df['Skills'] = df['Skills'].apply(
            lambda x: ", ".join([s.strip().lower() for s in str(x).split(',')]) if pd.notnull(x) else ""
        )
        
    # Save cleaned data
    df.to_csv("data/processed_jobs.csv", index=False)
    print("Data cleaned and saved to data/processed_jobs.csv")
    return df

if __name__ == "__main__":
    load_and_clean_data()
