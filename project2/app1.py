from flask import Flask, render_template, request, redirect, url_for
import pymongo
import os
from dotenv import load_dotenv

load_dotenv()
mongo_uri = os.getenv("MONGO_URI")
client = pymongo.MongoClient(mongo_uri)
db = client["form_data"]

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("form.html")

@app.route("/submit", methods=["POST"])
def submit():
    form_data = request.form.to_dict()
    try:
        db.users.insert_one(form_data)
        return redirect(url_for('success'))
    except Exception as e:
        return render_template("form.html", error=f"Not submitted, please try again: {str(e)}")

@app.route('/success')
def success():
    return "Data submitted successfully"

@app.route('/view')
def view():
    users = list(db.users.find({}, {'_id': 0}))
    return users

if __name__ == "__main__":
    app.run(debug=True, port=5001)
