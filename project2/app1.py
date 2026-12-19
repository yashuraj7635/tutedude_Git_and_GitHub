from flask import Flask, render_template, request, redirect, url_for,jsonify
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

@app.route("/todo", methods=["GET"])
def todo_page():
    return render_template("todo.html")

# 2. To-Do form ka data MongoDB mein save karne ke liye (POST request)
@app.route("/submit_todo_item", methods=["POST"])
def submit_todo_item():
    data = request.form.to_dict()

    if not data:
        return jsonify({"error": "Item Name and Item Description are required"}), 400

    # Correct indentation: if block ke bahar
    db.todo_items.insert_one(data)
    return redirect(url_for("todo_success"))

@app.route("/todo_success")
def todo_success():
    items = list(db.todo_items.find({}, {"_id": 0}))
    return jsonify({
        "message": "To-Do item added successfully!",
        "items": items
    }), 201

if __name__ == "__main__":
    app.run(debug=True)
