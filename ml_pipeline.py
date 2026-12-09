import pandas as pd
from sqlalchemy import create_engine
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report

# 1. Establish connection to PostgreSQL database
engine = create_engine('postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/churn_db')

# 2. Retrieve data directly via SQL query (no CSV usage)
query = """
SELECT customer_id, gender, senior_citizen, tenure, 
       internet_service, contract, monthly_charges, total_charges, churn 
FROM customers;
"""
df = pd.read_sql(query, engine)
print(f"Successfully retrieved {len(df)} records from PostgreSQL.")

# 3. Data Preprocessing
df['total_charges'] = pd.to_numeric(df['total_charges'], errors='coerce').fillna(0.0)
df['target'] = df['churn'].apply(lambda x: 1 if x == 'Yes' else 0)

# Encode categorical variables using One-Hot Encoding
features = ['senior_citizen', 'tenure', 'monthly_charges', 'total_charges', 'gender', 'internet_service', 'contract']
X = pd.get_dummies(df[features], drop_first=True)
y = df['target']

# Split dataset into training (80%) and testing (20%) sets
X_train, X_test, y_train, y_test, id_train, id_test = train_test_split(
    X, y, df['customer_id'], test_size=0.2, random_state=42
)

# 4. Initialize and train the Random Forest Classifier
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 5. Evaluate model performance on test data
predictions = model.predict(X_test)
probabilities = model.predict_proba(X_test)[:, 1]

print("\n--- Model Evaluation Metrics ---")
print(f"Accuracy : {accuracy_score(y_test, predictions):.4f}")
print(f"Precision: {precision_score(y_test, predictions):.4f}")
print(f"Recall   : {recall_score(y_test, predictions):.4f}")
print(f"F1-Score : {f1_score(y_test, predictions):.4f}")
print("\nDetailed Classification Report:")
print(classification_report(y_test, predictions))

# 6. Prepare prediction results and write back to PostgreSQL
results_df = pd.DataFrame({
    'customer_id': id_test,
    'predicted_churn': ['Yes' if p == 1 else 'No' for p in predictions],
    'churn_probability': probabilities.round(4)
})

results_df.to_sql('churn_predictions', engine, if_exists='replace', index=False)
print(f"Successfully inserted {len(results_df)} prediction records back into PostgreSQL.")