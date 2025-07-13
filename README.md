# Vaccination Data Project

## Project Description
This project processes, cleans, and stores vaccination-related data from various sources. It includes scripts to clean raw Excel data, set up a SQLite database, and populate the database with the cleaned data for further analysis or reporting.

## Directory Structure
```
Vaccination_Project/
  data/                  # Raw Excel data files
  output/cleaned_data/   # Cleaned CSV files
  scripts/               # Python scripts for data processing and database setup
  vaccination.db         # SQLite database file
  README.md              # Project documentation
```

## Requirements
- Python 3.7 or higher
- pip (Python package manager)

### Python Packages
- pandas
- openpyxl

## Setup Instructions

### 1. Clone or Download the Repository
Navigate to your desired directory and clone/download the project files.

### 2. Create a Virtual Environment
```
python -m venv venv
```

### 3. Activate the Virtual Environment
- **On Windows:**
  ```
  venv\Scripts\activate
  ```
- **On macOS/Linux:**
  ```
  source venv/bin/activate
  ```

### 4. Install Required Packages
```
pip install pandas openpyxl
```
```
cd /path/to/Vaccination_Project
python -m venv venv
venv\Scripts\activate
pip install pandas openpyxl
python scripts/clean_data.py
python scripts/db_setup.py
python scripts/populate_db.py
```
## Usage Instructions

### 1. Clean the Data
```
python scripts/clean_data.py
```
This will process the Excel files in `data/` and output cleaned CSVs to `output/cleaned_data/`.

### 2. Set Up the Database
```
python scripts/db_setup.py
```
This will create the necessary tables in `vaccination.db`.

### 3. Populate the Database
```
python scripts/populate_db.py
```
This will insert the cleaned data into the database.

