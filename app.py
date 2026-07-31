import pickle
from flask import Flask, render_template, request, jsonify
import pandas as pd
import numpy as np

data=pd.read_csv('cleaned_data.csv')
app = Flask(__name__)
app.config['TEMPLATES_AUTO_RELOAD'] = True
pipe_model = pickle.load(open('LinearRegressionModel.pkl', 'rb'))
@app.route('/')
def index():
    locations=sorted(data['location'].unique())
    return render_template('index.html',locations=locations )

@app.route('/predict', methods=['POST'])
def predict():
    location=request.form.get('location')
    bhk=float(request.form.get('bhk'))
    bath=float(request.form.get('bath'))
    total_sqft=float(request.form.get('total_sqft'))

    input_data = pd.DataFrame([[location, bhk, bath, total_sqft]], columns=['location', 'bhk', 'bath', 'total_sqft'])
    prediction = pipe_model.predict(input_data)
    return f"₹{prediction[0] * 100000:,.2f}"
if __name__ == '__main__':
    app.run(debug=True)