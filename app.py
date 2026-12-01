from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Branch A and Branch B say hi"

if __name__ == "__main__":
    app.run(port=5000)
