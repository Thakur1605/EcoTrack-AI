history=[]
print("STARTING APP....")
from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

model = pickle.load(open("model.pkl", "rb"))

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/predict', methods=['POST'])
def predict():
    pm25 = float(request.form['pm25'])
    pm10 = float(request.form['pm10'])
    no2 = float(request.form['no2'])
    co = float(request.form['co'])
   

    prediction = model.predict([[pm25, pm10, no2, co]])
    output = pm25 + pm10 + no2 + co
    
    status=""
    advice=""

    if output <= 50:
        status = "Good 😊"
        advice = "Air quality is good. Safe to go outside."

    elif output <= 100:
        status = "Moderate 😐"
        advice = "Air is okay but sensitive people should be careful."

    elif output <= 150:
        status = "Unhealthy 😷"
        advice = "Wear mask and avoid long outdoor exposure."

    else:
        status = "Very Unhealthy 🤢"
        advice = "Stay indoors and avoid outdoor activities."

    history.append([pm25,pm10,no2,co,status])    

    return render_template("index.html",
                       status=status,
                       advice=advice,
                       pm25=pm25,
                       pm10=pm10,
                       no2=no2,
                       co=co,
                       history=history)

if __name__ == "__main__":
    print("SERVER STARTED")
    app.run(debug=True, port=5000)