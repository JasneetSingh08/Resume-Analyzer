# AI Job Market Intelligence Platform (India)

A comprehensive data science project analyzing thousands of local job postings to identify in-demand skills, job trends, and predict salaries.

## Features
* **Data Processing:** Cleans and processes job market data.
* **NLP Skill Extraction:** Uses NLP techniques to identify key skills from job descriptions.
* **Salary Prediction Model:** Machine learning model (Random Forest) predicting salary based on title, skills, location, and experience.
* **Streamlit Dashboard:** Interactive, modern web application for data visualization and making predictions.

## Project Structure
* `data/`: Contains raw and processed datasets.
* `models/`: Contains the trained Machine Learning pipeline.
* `app.py`: Main Streamlit application.
* `generate_data.py`: Script to generate synthetic dataset.
* `preprocessing.py`: Cleans and normalizes raw data.
* `skill_extraction.py`: Extracts and counts skill frequencies.
* `salary_model.py`: Trains the Random Forest model.

## Installation

1. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. **Generate Data:**
   ```bash
   python generate_data.py
   ```
2. **Process Data & Extract Skills:**
   ```bash
   python preprocessing.py
   python skill_extraction.py
   ```
3. **Train Salary Model:**
   ```bash
   python salary_model.py
   ```
4. **Run Streamlit Dashboard:**
   ```bash
   streamlit run app.py
   ```
