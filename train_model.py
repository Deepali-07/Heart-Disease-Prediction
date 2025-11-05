import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib
import os

DATA_PATH = os.path.join('data', 'heart.csv')
MODEL_DIR = 'models'
MODEL_PATH = os.path.join(MODEL_DIR, 'heart_model.pkl')

os.makedirs(MODEL_DIR, exist_ok=True)

print('Loading dataset from', DATA_PATH)
df = pd.read_csv(DATA_PATH)
print('shape:' , df.shape)

initial_len = len(df)
df = df.dropna()
if len(df) != initial_len:
    print(f'Dropped {initial_len - len(df)} rows with NA')

if 'target' not in df.columns:
    for alt in ['heartdisease', 'HeartDisease', 'hd', 'presence']:
        if alt in df.columns:
            df = df.rename(columns={alt: 'target'})
            break

if 'target' not in df.columns:
    raise ValueError("No 'target' column found in the dataset. Please ensure the dataset is correct.")

X = df.drop('target', axis=1)
y = df['target']

for col in X.columns:
    if X[col].dtype == 'object':
        X[col] = pd.Categorical(X[col]).codes

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size = 0.2, random_state=42)

print('Training RandomForestClassifier...')
model = RandomForestClassifier(n_estimators=200, random_state=42, n_jobs=-1)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
acc = accuracy_score(y_test, y_pred)
print(f'Accuracy on test set: {acc:.4f}')
print('Classification report:\n', classification_report(y_test, y_pred))

joblib.dump(model, MODEL_PATH)
print('Model saved to', MODEL_PATH)