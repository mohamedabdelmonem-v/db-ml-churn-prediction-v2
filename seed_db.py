import pandas as pd
from sqlalchemy import create_engine

# Load raw dataset from CSV for initial database population
df = pd.read_csv('WA_Fn-UseC_-Telco-Customer-Churn.csv')