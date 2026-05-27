from flask import Flask, render_template, request, jsonify
import joblib
import pandas as pd
import numpy as np

app = Flask(__name__)

# Load the trained model
try:
    model = joblib.load('model.pkl')
except:
    print("Model not found. Please run train_model.py first.")
    model = None

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if model is None:
        return render_template('index.html', prediction_text="Error: Model not trained yet.")

    try:
        # Get data from HTML form
        area = float(request.form['area'])
        bedrooms = int(request.form['bedrooms'])
        age = int(request.form['age'])

        # Prepare features for prediction
        features = np.array([[area, bedrooms, age]])
        
        # Make prediction
        prediction = model.predict(features)
        output = round(prediction[0], 2)

        return render_template('index.html', 
                             prediction_text=f'Predicted House Price: ${output:,}')
    
    except Exception as e:
        return render_template('index.html', 
                             prediction_text=f'Error in prediction: {str(e)}')

if __name__ == "__main__":
    app.run(debug=True)
