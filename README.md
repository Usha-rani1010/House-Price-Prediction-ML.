# 🏠 House Price Prediction - ML Web Application

A beginner-friendly Machine Learning web application built using **Flask** and **scikit-learn** to predict house prices based on Area, Bedrooms, and Age.

## 🚀 Features
- **Linear Regression Model**: Simple and effective for numerical predictions.
- **Flask Web Interface**: Easy-to-use form for inputs.
- **Data Visualization**: Real-time plot showing Area vs Price.
- **Ready-to-Use Dataset**: Comes with a small synthetic dataset (`data.csv`).

## 📁 Project Structure
```text
House prediction_ml/
├── static/
│   ├── css/
│   │   └── style.css      # Custom styling
│   └── plot.png           # Generated visualization
├── templates/
│   └── index.html         # Web page structure
├── app.py                 # Flask server
├── train_model.py         # Model training script
├── data.csv               # Synthetic dataset
├── model.pkl              # Saved ML model (binary)
├── requirements.txt       # Dependencies
└── README.md              # Project documentation
```

## 🛠️ How to Run the Project

### 1. Prerequisites
Ensure you have Python installed. You can check by running:
```bash
python --version
```

### 2. Install Dependencies
Open your terminal/command prompt and run:
```bash
pip install -r requirements.txt
```

### 3. Train the Model
Before running the app, you need to train the machine learning model:
```bash
python train_model.py
```
This will create `model.pkl` and `static/plot.png`.

### 4. Run the Flask App
Start the web server:
```bash
python app.py
```
After running this, open your browser and go to:
[http://127.0.0.1:5000/](http://127.0.0.1:5000/)

## 🌐 How Flask Works
Flask is a **web framework** for Python. It acts as a bridge between your Python code and the browser:
1. **Routing**: It tells the browser which function to run when a specific URL (like `/` or `/predict`) is visited.
2. **Templates**: It uses HTML files (jinja2) to display information.
3. **Handling Requests**: When you click "Predict", Flask receives the data from the form, sends it to the ML model, and sends the result back to the HTML page.

## 🐙 How to Upload to GitHub
1. Create a new repository on [GitHub](https://github.com/new).
2. Open terminal in your project folder and run:
```bash
git init
git add .
git commit -m "Initial commit: House Price Prediction App"
git branch -M main
git remote add origin <your-repo-link>
git push -u origin main
```

---
Made with ❤️ for Beginners.
