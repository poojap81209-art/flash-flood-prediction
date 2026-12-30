from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

with open('model.pkl','rb') as f:
    model = pickle.load(f)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    data = [[float(request.form[x]) for x in ['rainfall','duration','prev_rain','soil','river','temp','slope','land','drainage']]]
    pred = model.predict(data)[0]
    risk = ["Low Risk","Medium Risk","High Risk"][pred]
    return risk
  if __name__ == '__main__':
    app.run(debug=True)
