# -*- coding: utf-8 -*-
"""
Created on Wed Feb  4 11:39:08 2026

@author: Raghunath HV
"""

import pandas as pd
from sklearn.ensemble import RandomForestRegressor, IsolationForest
import joblib

df = pd.read_csv("network_data.csv")

df["sent_lag"] = df["bytes_sent"].shift(1)
df["recv_lag"] = df["bytes_received"].shift(1)
df.dropna(inplace=True)

X = df[["sent_lag", "recv_lag"]]
y = df["bytes_received"]

# Traffic Prediction Model
rf = RandomForestRegressor(n_estimators=100)
rf.fit(X, y)

# Anomaly Detection Model
iso = IsolationForest(contamination=0.05)
iso.fit(X)

joblib.dump(rf, "traffic_predictor.pkl")
joblib.dump(iso, "anomaly_detector.pkl")

print("Models trained and saved")
