from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
return jsonify(status="Branch B message")

if __name__ == "__main__":
app.run(port=5000)
