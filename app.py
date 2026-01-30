# app.py
from flask import Flask, render_template, request
from logic import get_response

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    response = ""
    if request.method == "POST":
        user_query = request.form["query"]
        response = get_response(user_query)
    return render_template("index.html", response=response)

if __name__ == "__main__":
    app.run(debug=True)
