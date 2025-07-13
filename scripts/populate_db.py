import pandas as pd
from sqlalchemy import create_engine

engine = create_engine('sqlite:///../vaccination.db')
cleaned_dir = '../output/cleaned_data'

tables = {
    "COVERAGE": "coverage_cleaned.csv",
    "INCIDENCE": "incidence_cleaned.csv",
    "REPORTED": "reported_cleaned.csv",
    "SCHEDULE": "schedule_cleaned.csv",
    "INTRODUCTION": "introduction_cleaned.csv"
}

for table, file in tables.items():
    df = pd.read_csv(f"{cleaned_dir}/{file}")
    df.to_sql(table, con=engine, if_exists='replace', index=False)
    print(f"{table} inserted.")
