# Customer Churn Prediction (PostgreSQL + Machine Learning)

Two-way integration: customer data is read from PostgreSQL, a Random Forest model
predicts churn, and the predictions are written back to the database.

Database Schema
The database (churn_db) is normalized to Third Normal Form (3NF) across two relational tables linked via a foreign key constraint and optimized with B-Tree indexes (idx_customer_contract and idx_pred_customer).

1. customers Table
Stores core demographic, service subscription, and billing records for 7,043 telecom subscribers.
Column Name	Data Type	Constraints	Description
customer_id	VARCHAR(20)	PRIMARY KEY	Unique alphanumeric subscriber identifier
gender	VARCHAR(10)	
Subscriber gender (Male / Female)
senior_citizen	INT	
Senior citizen flag (1 = Yes, 0 = No)
tenure	INT	
Number of months with the company
internet_service	VARCHAR(30)	
Internet plan (DSL, Fiber optic, No)
contract	VARCHAR(30)	Indexed (B-Tree)	Billing term (Month-to-month, One year, Two year)
monthly_charges	FLOAT	
Recurring monthly charge ($)
total_charges	FLOAT	
Cumulative billed amount ($)
churn	VARCHAR(5)	
Historical ground-truth churn label (Yes / No)


2. churn_predictions Table
Persists model inference outputs and timestamps for 1,409 evaluated test subscribers.
Column Name	Data Type	Constraints	Description
prediction_id	SERIAL	PRIMARY KEY	Auto-incrementing unique prediction ID
customer_id	VARCHAR(20)	FOREIGN KEY → customers(customer_id)	Enforces referential integrity
predicted_churn	VARCHAR(5)	
Binary model prediction (Yes / No)
churn_probability	FLOAT	
Predicted churn probability (0.0000 to 1.0000)
prediction_date	TIMESTAMP	DEFAULT CURRENT_TIMESTAMP	Timestamp of inference insertion


Model Evaluation & Results
The baseline Random Forest Classifier (100 estimators, random_state=42) was evaluated on an 80/20 train-test split (1,409 test records), alongside comparative experiments to evaluate minority-class churn detection:
Primary Model Performance (Random Forest)
Metric	Score	Description
Accuracy	77.57%	Overall proportion of correctly classified customers (1,093 / 1,409)
Precision (Class 1)	58.82%	Proportion of predicted churners who actually churned
Recall (Class 1)	48.65%	Proportion of actual churners successfully identified
F1-Score (Class 1)	53.25%	Harmonic mean of precision and recall for the churn class


Comparative Model Benchmark
Model	Accuracy	Precision	Recall	F1-Score
Random Forest (Baseline)	77.57%	58.82%	48.65%	53.25%
Random Forest (Balanced, depth 8)	76.51%	53.48%	81.08%	64.45%
Logistic Regression	80.91%	67.35%	52.97%	59.30%
Query Latency: Verified via PostgreSQL EXPLAIN ANALYZE at 6.84 ms (0.0068 s) for the dashboard's DISTINCT ON + INNER JOIN query.


Interactive Dashboard Preview
Project Structure
db-ml-churn-prediction-v2/
├── docs/
│   ├── architecture_diagram.png
│   ├── er_diagram.png
│   └── dashboard_screenshot.png
├── schema.sql          # PostgreSQL DDL tables and B-Tree indexes
├── seed_db.py          # One-time ETL script to clean and load Kaggle CSV into PostgreSQL
├── ml_pipeline.py      # Reads from PostgreSQL, trains Random Forest, writes predictions back
├── app.py              # Streamlit analytics dashboard querying joined tables
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation


## Setup
1. Create a database named `churn_db` and run `schema.sql` in it.
2. Replace `YOUR_PASSWORD` in the Python files with your PostgreSQL password.
3. Download the dataset from https://www.kaggle.com/datasets/blastchar/telco-customer-churn
   and place the CSV in the project folder.
4. Run:

```
py -m pip install -r requirements.txt
py seed_db.py
py ml_pipeline.py
py -m streamlit run app.py
```