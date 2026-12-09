# Customer Churn Prediction (PostgreSQL + Machine Learning)

Two-way integration: customer data is read from PostgreSQL, a Random Forest model
predicts churn, and the predictions are written back to the database.

## Files
- `schema.sql` - tables and indexes
- `seed_db.py` - one-time import of the Kaggle dataset
- `ml_pipeline.py` - read, train, evaluate, write predictions back
- `app.py` - Streamlit dashboard (latest prediction per customer)
- `compare_models.py` - model comparison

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
