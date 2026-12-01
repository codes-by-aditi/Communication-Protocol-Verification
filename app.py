from flask import Flask, render_template, request, jsonify
from protocol import verify_sequence, explore_product, TRANSITIONS

app = Flask(__name__)

@app.route("/")
def home():
    analysis = explore_product()
    return render_template("index.html", analysis=analysis, transitions=TRANSITIONS)

@app.route("/api/verify", methods=["POST"])
def verify():
    data = request.get_json(silent=True) or {}
    actions = data.get("actions", [])
    if not isinstance(actions, list) or not all(isinstance(x, str) for x in actions):
        return jsonify({"error": "Actions must be a list of strings."}), 400
    return jsonify(verify_sequence(actions))

@app.route("/api/analysis")
def analysis_api():
    return jsonify(explore_product())

if __name__ == "__main__":
    import webbrowser
    from threading import Timer

    url = "http://localhost:5000"

    print("\n========================================")
    print(" PS05 Protocol Verification Website")
    print("========================================")
    print(f"Website URL: {url}")
    print("Starting website...")

    Timer(1.5, lambda: webbrowser.open(url)).start()

    app.run(debug=False, port=5000)