# app.py
from flask import Flask, jsonify

app = Flask(__name__)

# A simple route
@app.route('/')
def home():
    return jsonify({"message": "Hello, CI/CD!"})

# Another route to demonstrate changes
@app.route('/greet/<name>')
def greet(name):
    return jsonify({"message": f"Hello, {name}!"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
