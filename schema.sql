-- Create the main customers table
CREATE TABLE customers (
    customer_id VARCHAR(20) PRIMARY KEY,
    gender VARCHAR(10),
    senior_citizen INT,
    tenure INT,
    internet_service VARCHAR(30),
    contract VARCHAR(30),
    monthly_charges FLOAT,
    total_charges FLOAT,
    churn VARCHAR(5)
);

-- Create the machine learning predictions table
CREATE TABLE churn_predictions (
    prediction_id SERIAL PRIMARY KEY,
    customer_id VARCHAR(20) REFERENCES customers(customer_id),
    predicted_churn VARCHAR(5),
    churn_probability FLOAT,
    prediction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create an index on the contract column to optimize query performance
CREATE INDEX idx_customer_contract ON customers(contract);

CREATE INDEX idx_pred_customer ON churn_predictions(customer_id, prediction_date DESC);