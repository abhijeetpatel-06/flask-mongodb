from flask import Flask, render_template, request, redirect, jsonify
from pymongo import MongoClient
from dotenv import load_dotenv
import os
import json

load_dotenv()

app = Flask(__name__)

# MongoDB Atlas Connection
MONGO_URI = os.getenv("MONGO_URI")

client = MongoClient(MONGO_URI)

db = client["studentDB"]
collection = db["students"]


# -------------------------
# API Route
# -------------------------
@app.route("/api")
def api():

    with open("data.json", "r") as file:
        data = json.load(file)

    return jsonify(data)


# -------------------------
# Home Page
# -------------------------
@app.route("/")
def home():
    return render_template("index.html")


# -------------------------
# Form Submission
# -------------------------
@app.route("/submit", methods=["POST"])
def submit():

    try:

        name = request.form["name"]
        email = request.form["email"]
        course = request.form["course"]

        document = {
            "name": name,
            "email": email,
            "course": course
        }

        collection.insert_one(document)

        return redirect("/success")

    except Exception as e:
        return render_template("index.html", error=str(e))


# -------------------------
# Success Page
# -------------------------
@app.route("/success")
def success():
    return render_template("success.html")

@app.route("/submittodoitem", methods=["POST"])
def submit():

    itemName=request.form["itemName"]
    itemDescription=request.form["itemDescription"]

    collection.insert_one({
        "itemName":itemName,
        "itemDescription":itemDescription
    })

    return "Saved"


if __name__ == "__main__":
    app.run(debug=True)