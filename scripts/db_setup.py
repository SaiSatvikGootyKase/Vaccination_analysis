from sqlalchemy import create_engine, text

engine = create_engine('sqlite:///../vaccination.db')

# Define table creation queries
create_queries = {
    "COVERAGE": """
        CREATE TABLE IF NOT EXISTS COVERAGE (
            GROUP_ TEXT, CODE TEXT, NAME TEXT, YEAR INTEGER,
            ANTIGEN TEXT, ANTIGEN_DESCRIPTION TEXT,
            COVERAGE_CATEGORY TEXT, COVERAGE_CATEGORY_DESCRIPTION TEXT,
            TARGET_NUMBER INTEGER, DOSES INTEGER, COVERAGE REAL
        );
    """,
    "INCIDENCE": """
        CREATE TABLE IF NOT EXISTS INCIDENCE (
            GROUP_ TEXT, CODE TEXT, NAME TEXT, YEAR INTEGER,
            DISEASE TEXT, DISEASE_DESCRIPTION TEXT,
            DENOMINATOR TEXT, INCIDENCE_RATE REAL
        );
    """,
    "REPORTED": """
        CREATE TABLE IF NOT EXISTS REPORTED (
            GROUP_ TEXT, CODE TEXT, NAME TEXT, YEAR INTEGER,
            DISEASE TEXT, DISEASE_DESCRIPTION TEXT, CASES INTEGER
        );
    """,
    "SCHEDULE": """
        CREATE TABLE IF NOT EXISTS SCHEDULE (
            ISO_3_CODE TEXT, COUNTRY_NAME TEXT, WHO_REGION TEXT, YEAR INTEGER,
            VACCINECODE TEXT, VACCINE_DESCRIPTION TEXT, SCHEDULE INTEGER,
            TARGETPOP TEXT, TARGETPOP_DESCRIPTION TEXT,
            GEOAREA TEXT, AGEADMINISTERED TEXT, SOURCECOMMENT TEXT
        );
    """,
    "INTRODUCTION": """
        CREATE TABLE IF NOT EXISTS INTRODUCTION (
            ISO_3_CODE TEXT, COUNTRY_NAME TEXT, WHO_REGION TEXT, YEAR INTEGER,
            DESCRIPTION TEXT, INTRO TEXT
        );
    """
}

with engine.connect() as conn:
    for table, query in create_queries.items():
        conn.execute(text(query))
        print(f"Table {table} created.")
