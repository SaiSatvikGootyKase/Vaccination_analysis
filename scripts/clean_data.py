import pandas as pd
import os

# Input Paths
data_dir = '../data'
output_dir = '../output/cleaned_data'
os.makedirs(output_dir, exist_ok=True)

files = {
    "coverage": "coverage_data.xlsx",
    "incidence": "incidence_rate_data.xlsx",
    "reported": "reported_cases_data.xlsx",
    "schedule": "vaccine_schedule_data.xlsx",
    "introduction": "vaccine_introduction_data.xlsx"
}

# Load and clean each dataset
def clean_and_save(name, filename):
    df = pd.read_excel(os.path.join(data_dir, filename))
    df.dropna(how='all', inplace=True)  # Drop fully empty rows
    df.columns = df.columns.str.strip().str.upper().str.replace(" ", "_")
    df.to_csv(os.path.join(output_dir, f"{name}_cleaned.csv"), index=False)
    print(f"{name} cleaned and saved as CSV.")

for name, filename in files.items():
    clean_and_save(name, filename)
