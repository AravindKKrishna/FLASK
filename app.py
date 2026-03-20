from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load model
model = pickle.load(open('model.pkl', 'rb'))

@app.route('/')
def home():
    return render_template('predict.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        num = float(request.form['number'])
    except:
        return "Invalid input"
    prediction = model.predict([[num]])
    return f"Prediction  value  is {prediction[0]}"

if __name__ == "__main__":
    app.run(debug=True)