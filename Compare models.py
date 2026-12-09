import pandas as pd
from sqlalchemy import create_engine
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

engine = create_engine('postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/churn_db')
df = pd.read_sql("SELECT * FROM customers;", engine)

features = ['senior_citizen', 'tenure', 'monthly_charges', 'total_charges',
            'gender', 'internet_service', 'contract']
X = pd.get_dummies(df[features], drop_first=True)
y = (df['churn'] == 'Yes').astype(int)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

models = {
    'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),
    'Random Forest (balanced, depth 8)': RandomForestClassifier(
        n_estimators=100, max_depth=8, class_weight='balanced', random_state=42),
    'Logistic Regression': make_pipeline(StandardScaler(), LogisticRegression()),
}
for name, model in models.items():
    pred = model.fit(X_train, y_train).predict(X_test)
    print(f"{name}: accuracy={accuracy_score(y_test, pred):.4f} "
          f"precision={precision_score(y_test, pred):.4f} "
          f"recall={recall_score(y_test, pred):.4f} "
          f"f1={f1_score(y_test, pred):.4f}")