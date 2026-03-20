from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

model = pickle.load(open('model.pkl', 'rb'))

@app.route('/')
def home():
    return render_template('predict.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        num = float(request.form['number'])
        prediction = model.predict([[num]])
        result = prediction[0]
        return render_template('predict.html', prediction=result)
    except:
        return render_template('predict.html', prediction="Invalid input")

if __name__ == "__main__":
    app.run(debug=True)