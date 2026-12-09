import pandas as pd
from sqlalchemy import create_engine

# Load raw dataset from CSV for initial database population
df = pd.read_csv('WA_Fn-UseC_-Telco-Customer-Churn.csv')

# Rename columns to match the PostgreSQL table schema
df = df.rename(columns={
    'customerID': 'customer_id',
    'gender': 'gender',
    'SeniorCitizen': 'senior_citizen',
    'tenure': 'tenure',
    'InternetService': 'internet_service',
    'Contract': 'contract',
    'MonthlyCharges': 'monthly_charges',
    'TotalCharges': 'total_charges',
    'Churn': 'churn'
})

# Select only the required columns
columns_to_keep = [
    'customer_id', 'gender', 'senior_citizen', 'tenure', 
    'internet_service', 'contract', 'monthly_charges', 'total_charges', 'churn'
]
df = df[columns_to_keep]

# Clean total_charges column by converting non-numeric spaces to 0.0
df['total_charges'] = pd.to_numeric(df['total_charges'], errors='coerce').fillna(0.0)

# Connect to PostgreSQL and insert records into the customers table
engine = create_engine('postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/churn_db')
df.to_sql('customers', engine, if_exists='append', index=False)

print(f"Successfully seeded {len(df)} customer records into PostgreSQL.")