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

# 1. To-Do page dikhane ke liye (GET request)
@app.route("/todo", methods=["GET"])
def todo_page():
    return render_template("todo.html")

# 2. To-Do form ka data MongoDB mein save karne ke liye (POST request)
@app.route("/submittodoitem", methods=["POST"])
def submit_todo_item():
    data = request.get_json(silent=True) or request.form.to_dict()
    item_name = data.get("itemName")
    item_description = data.get("itemDescription")

    if not item_name or not item_description:
        return jsonify({"error": "Item Name and Item Description are required"}), 400

    # Aapke existing MongoDB collection mein insert karein

    db.todo_items.insert_one({
        "itemName": item_name,
        "itemDescription": item_description
    
    })

    return jsonify({"message": "To-Do item added successfully!"}), 201


if __name__ == "__main__":
    app.run(debug=True, port=5001)
