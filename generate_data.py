import pandas as pd
import numpy as np
import random
import os

def generate_job_data(num_samples=3000):
    np.random.seed(42)
    random.seed(42)
    
    titles = [
        "Data Scientist", "Data Engineer", "Machine Learning Engineer",
        "Data Analyst", "AI Engineer", "Business Analyst", "Python Developer"
    ]
    
    locations = [
        "Bangalore", "Mumbai", "Pune", "Hyderabad", "Delhi NCR", "Chennai", "Remote"
    ]
    
    companies = [
        "TCS", "Infosys", "Wipro", "HCL", "Tech Mahindra", "Amazon", "Google", 
        "Microsoft", "Flipkart", "Fractal Analytics", "Mu Sigma", "Startup Inc", 
        "Data Corp", "AI Solutions"
    ]
    
    all_skills = [
        "Python", "SQL", "R", "Java", "C++", "AWS", "Azure", "GCP", 
        "Machine Learning", "Deep Learning", "NLP", "Computer Vision",
        "TensorFlow", "PyTorch", "Scikit-Learn", "Keras",
        "Pandas", "NumPy", "Matplotlib", "Seaborn", "Plotly",
        "Tableau", "Power BI", "Excel",
        "Spark", "Hadoop", "Kafka", "Airflow",
        "Docker", "Kubernetes", "Git", "CI/CD"
    ]
    
    data = []
    
    for i in range(num_samples):
        title = random.choice(titles)
        location = random.choice(locations)
        company = random.choice(companies)
        
        # Skills base depending on title
        if "Scientist" in title or "Machine Learning" in title or "AI" in title:
            base_skills = ["Python", "Machine Learning", "SQL"]
            core_pool = ["Deep Learning", "NLP", "Computer Vision", "TensorFlow", "PyTorch", "Scikit-Learn", "Pandas", "NumPy", "Docker"]
            num_extra = random.randint(3, 6)
            salary_base = 1200000
        elif "Engineer" in title or "Developer" in title:
            base_skills = ["Python", "SQL"]
            core_pool = ["AWS", "Azure", "GCP", "Spark", "Hadoop", "Docker", "Kubernetes", "Git", "Airflow", "Kafka", "CI/CD"]
            num_extra = random.randint(3, 6)
            salary_base = 1000000
        else: # Analyst
            base_skills = ["SQL", "Excel"]
            core_pool = ["Python", "R", "Tableau", "Power BI", "Pandas", "Matplotlib", "Seaborn"]
            num_extra = random.randint(3, 5)
            salary_base = 600000
            
        selected_skills = base_skills + random.sample(core_pool, min(num_extra, len(core_pool)))
        random.shuffle(selected_skills)
        skills_str = ", ".join(selected_skills)
        
        experience_yrs = random.randint(0, 15)
        
        # Salary calculation based on factors
        exp_multiplier = 1 + (experience_yrs * 0.15)
        # Location premium
        loc_multiplier = 1.3 if location in ["Bangalore", "Mumbai"] else (1.15 if location in ["Pune", "Hyderabad", "Delhi NCR"] else 1.0)
        
        salary_actual = int(salary_base * exp_multiplier * loc_multiplier * random.uniform(0.85, 1.25))
        
        # Round to nearest 10000
        salary_actual = round(salary_actual / 10000) * 10000
        
        description = f"We are looking for a highly motivated {title} to join our team at {company} in {location}. "
        description += f"The ideal candidate will have {experience_yrs}+ years of experience and strong proficiency in the following skills: {skills_str}. "
        description += f"Responsibilities include analyzing data, building models, and communicating insights to stakeholders."
        
        data.append({
            "Job Title": title,
            "Company": company,
            "Location": location,
            "Experience (Years)": experience_yrs,
            "Skills": skills_str,
            "Job Description": description,
            "Salary (INR)": salary_actual
        })
        
    df = pd.DataFrame(data)
    
    os.makedirs("data", exist_ok=True)
    df.to_csv("data/job_postings.csv", index=False)
    print(f"Generated {num_samples} job postings in data/job_postings.csv")

if __name__ == "__main__":
    generate_job_data(3000)
