from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "API funcionando correctamente"
    })

@app.route("/status")
def status():
    return jsonify({
        "status": "ok",
        "version": "1.0"
    })

if __name__ == "__main__":
    app.run(debug=True)

@app.route("/users")
def users():
    return jsonify([
        {"id": 1, "name": "Ana"},
        {"id": 2, "name": "Pedro"}
    ])