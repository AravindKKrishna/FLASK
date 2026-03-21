from flask import Flask, request, jsonify
import pickle
import numpy as np

app = Flask(__name__)

model = pickle.load(open('model.pkl', 'rb'))

@app.route('/')
def home():
    return "ML API is running 🚀"

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()

        area = float(data['area'])
        bedrooms = float(data['bedrooms'])
        age = float(data['age'])

        features = np.array([[area, bedrooms, age]])

        prediction = model.predict(features)
        result = round(prediction[0], 2)

        return jsonify({
            "area": area,
            "bedrooms": bedrooms,
            "age": age,
            "predicted_price": result
        })
    
        
    except Exception as e:
        return jsonify({"error": str(e)})
    

if __name__ == "__main__":
     app.run(debug=True)