from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Six-digit passcode: 1 January 2008
PASSCODE = "112008"

@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")

@app.route("/unlock", methods=["POST"])
def unlock():
    data = request.get_json(silent=True) or {}
    if data.get("code") == PASSCODE:
        return jsonify({"ok": True})
    return jsonify({"ok": False}), 401

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
