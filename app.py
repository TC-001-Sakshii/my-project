from flask import Flask, jsonify

app=Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "hello"
    })

@app.route("/health")
def pen():
    return jsonify({
        "status": "healthy"
    })

if __name__=="__main__":
    app.run(debug=True)

