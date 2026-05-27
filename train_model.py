import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import joblib
import os

# 1. Load Data
print("Loading data...")
df = pd.read_csv('data.csv')
print(df.head())

# 2. Data Preprocessing
# In this simple example, we don't have missing values or categorical data.
# We'll just define our Features (X) and Target (y)
X = df[['Area', 'Bedrooms', 'Age']]
y = df['Price']

# 3. Train-Test Split
# We'll use 80% of data for training and 20% for testing
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Model Training
print("Training model...")
model = LinearRegression()
model.fit(X_train, y_train)

# 5. Prediction & Accuracy Score
y_pred = model.predict(X_test)
score = model.score(X_test, y_test)
print(f"Model R-squared Score: {score:.2f}")

# 6. Data Visualization
# Let's visualize Area vs Price
plt.figure(figsize=(10, 6))
plt.scatter(df['Area'], df['Price'], color='blue', label='Data points')
plt.plot(df['Area'], model.predict(df[['Area', 'Bedrooms', 'Age']]), color='red', label='Trend line')
plt.title('House Price Prediction - Area vs Price')
plt.xlabel('Area (sq ft)')
plt.ylabel('Price ($)')
plt.legend()
plt.grid(True)

# Create static folder if it doesn't exist to save plot
if not os.path.exists('static'):
    os.makedirs('static')
plt.savefig('static/plot.png')
print("Visualization saved to static/plot.png")

# 7. Save the Model
joblib.dump(model, 'model.pkl')
print("Model saved as model.pkl")
