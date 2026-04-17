import pandas as pd
import numpy as np
import os
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import logging

logging.basicConfig(level=logging.INFO)

def train_model(filepath="data/processed_jobs.csv"):
    try:
        df = pd.read_csv(filepath)
    except FileNotFoundError:
        logging.error(f"File not found: {filepath}")
        return None
    
    # Feature Engineering
    # Let's count the number of skills
    df['Num_Skills'] = df['Skills'].apply(lambda x: len(str(x).split(',')) if pd.notnull(x) and str(x).strip() != "" else 0)
    
    # Features & Target
    X = df[['Job Title', 'Location', 'Experience (Years)', 'Num_Skills']]
    y = df['Salary (INR)']
    
    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Preprocessing pipeline
    categorical_features = ['Job Title', 'Location']
    categorical_transformer = OneHotEncoder(handle_unknown='ignore')
    
    preprocessor = ColumnTransformer(
        transformers=[
            ('cat', categorical_transformer, categorical_features)
        ],
        remainder='passthrough' # pass Experience and Num_Skills
    )
    
    # Random Forest Regressor
    rf_model = RandomForestRegressor(n_estimators=100, random_state=42)
    
    # Bundle preprocessing and modeling code in a pipeline
    pipeline = Pipeline(steps=[('preprocessor', preprocessor),
                               ('model', rf_model)])
                               
    logging.info("Training Random Forest Regressor...")
    pipeline.fit(X_train, y_train)
    
    # Predictions
    y_pred = pipeline.predict(X_test)
    
    # Evaluation Metrics
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    
    logging.info(f"Model Training Complete.")
    logging.info(f"RMSE: {rmse:.2f}")
    logging.info(f"MAE: {mae:.2f}")
    logging.info(f"R2 Score: {r2:.4f}")
    
    # Save the pipeline
    os.makedirs("models", exist_ok=True)
    joblib.dump(pipeline, "models/salary_rf_model.pkl")
    logging.info("Model saved to models/salary_rf_model.pkl")
    
    return pipeline

if __name__ == "__main__":
    train_model()
