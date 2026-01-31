import pandas as pd
import numpy as np
import pickle
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import warnings
warnings.filterwarnings('ignore')

print("Loading data...")
df = pd.read_csv('parkinsons.data')
df = df.drop('name', axis=1)
X = df.drop('status', axis=1)
y = df['status']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

models = {
    'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),
    'Gradient Boosting': GradientBoostingClassifier(n_estimators=100, random_state=42),
    'SVM': SVC(kernel='rbf', random_state=42, probability=True),
    'Logistic Regression': LogisticRegression(max_iter=1000, random_state=42)
}

results = {}
best_model, best_name, best_acc = None, "", 0

for name, model in models.items():
    model.fit(X_train_scaled, y_train)
    acc = accuracy_score(y_test, model.predict(X_test_scaled))
    results[name] = acc
    print(f"{name}: {acc:.4f}")
    if acc > best_acc:
        best_acc, best_model, best_name = acc, model, name

with open('parkinsons_model.pkl', 'wb') as f:
    pickle.dump(best_model, f)
with open('scaler.pkl', 'wb') as f:
    pickle.dump(scaler, f)
with open('model_metadata.pkl', 'wb') as f:
    pickle.dump({'feature_names': X.columns.tolist(), 'model_name': best_name}, f)

pd.DataFrame(list(results.items()), columns=['Model', 'Accuracy']).to_csv('model_comparison.csv', index=False)
print(f"\nBest: {best_name} ({best_acc:.4f})")
