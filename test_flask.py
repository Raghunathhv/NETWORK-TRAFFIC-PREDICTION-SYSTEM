# -*- coding: utf-8 -*-
"""
Created on Wed Feb  4 12:01:50 2026

@author: Raghunath HV
"""

from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "Flask is working!"

app.run()
