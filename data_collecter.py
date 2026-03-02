# -*- coding: utf-8 -*-
"""
Created on Wed Feb  4 11:35:17 2026

@author: Raghunath HV
"""

import psutil
import time
import pandas as pd
from datetime import datetime

data = []

print("Collecting real-time network traffic...")

for i in range(100):  # 5 minutes data
    net = psutil.net_io_counters()
    data.append([
        datetime.now(),
        net.bytes_sent,
        net.bytes_recv
    ])
    time.sleep(1)

df = pd.DataFrame(data, columns=[
    "timestamp", "bytes_sent", "bytes_received"
])

df.to_csv("network_data.csv", index=True)
print("Dataset created: network_data.csv")
