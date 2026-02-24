import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score
import joblib

# Load dataset
df = pd.read_csv('data/india_crop_yield.csv')

# Encode Crop_Type
df = pd.get_dummies(df, columns=['Crop_Type'], drop_first=False)

# Features and target
X = df.drop('Production_tonnes', axis=1)
y = df['Production_tonnes']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Model
model = RandomForestRegressor(n_estimators=200, random_state=42)
model.fit(X_train, y_train)

# Predict and evaluate
y_pred = model.predict(X_test)
score = r2_score(y_test, y_pred)
print(f"✅ Model trained with R² score: {score}")

# Save model
joblib.dump(model, 'crop_model.pkl')
