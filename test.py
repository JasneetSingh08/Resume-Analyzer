import pandas as pd
import joblib

df_jobs = pd.read_csv("data/processed_jobs.csv")
df_skills = pd.read_csv("data/skill_frequency.csv")
model = joblib.load("models/salary_rf_model.pkl")

input_data = pd.DataFrame({
    'Job Title': ["Data Scientist"],
    'Location': ["Bangalore"],
    'Experience (Years)': [3],
    'Num_Skills': [2]
})

try:
    prediction = model.predict(input_data)[0]
    print(f"Prediction: {prediction}")
except Exception as e:
    import traceback
    traceback.print_exc()
