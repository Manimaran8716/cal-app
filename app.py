from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Calculator App Running"

@app.route("/add")
def add():
    return str(10 + 5)

app.run(host="0.0.0.0", port=80)
