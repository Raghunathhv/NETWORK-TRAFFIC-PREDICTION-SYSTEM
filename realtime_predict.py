import psutil
import joblib
import pandas as pd
import os

# Ensure correct path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

rf_path = os.path.join(BASE_DIR, "traffic_predictor.pkl")
iso_path = os.path.join(BASE_DIR, "anomaly_detector.pkl")

rf = joblib.load(rf_path)
iso = joblib.load(iso_path)

def predict_network():
    net = psutil.net_io_counters()

    data = pd.DataFrame(
        [[net.bytes_sent, net.bytes_recv]],
        columns=["sent_lag", "recv_lag"]
    )

    prediction = rf.predict(data)[0]
    anomaly = iso.predict(data)[0]

    return prediction, anomaly
