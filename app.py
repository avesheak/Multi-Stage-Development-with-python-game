from flask import Flask

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return "Rock Paper Scissors Server"

@app.route("/play", methods=["POST"])
def play():
    return "Game is running"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)