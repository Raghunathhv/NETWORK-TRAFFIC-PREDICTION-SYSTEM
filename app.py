# -*- coding: utf-8 -*-
"""
Created on Wed Feb  4 11:40:46 2026

@author: Raghunath HV
"""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from flask import Flask, render_template
from realtime_predict import predict_network

app = Flask(__name__)

@app.route("/")
def dashboard():
    prediction, anomaly = predict_network()

    status = "Normal"
    if anomaly == -1:
        status = "⚠️ Anomaly Detected"

    return render_template(
        "index.html",
        predicted_traffic=round(prediction, 2),
        status=status
    )
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000, debug=False)

