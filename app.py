import requests
from flask import Flask

ap = Flask(__name__)

@app.route("/")
def home():
    return "hello"
