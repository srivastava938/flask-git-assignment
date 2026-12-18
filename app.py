from flask import Flask, jsonify, request, render_template
from pymongo import MongoClient
import json
import os

app = Flask(__name__)

# MongoDB connection (environment variable MONGO_URI ya local MongoDB)
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
client = MongoClient(MONGO_URI)
db = client["todo_db"]
todo_collection = db["items"]

@app.route('/')
def home():
    return "Hello! Flask Git Assignment is running."

@app.route('/api')
def api_data():
    with open('data.json', 'r') as f:
        data = json.load(f)
    return jsonify(data)

@app.route('/todo')
def todo_page():
    return render_template('todo.html')

@app.route('/submittodoitem', methods=['POST'])
def submit_todo_item():
    data = request.get_json(silent=True) or request.form
    item_name = data.get('itemName')
    item_description = data.get('itemDescription')

    if not item_name or not item_description:
        return jsonify({"error": "itemName and itemDescription are required"}), 400

    todo_item = {
        "itemName": item_name,
        "itemDescription": item_description
    }
    todo_collection.insert_one(todo_item)
    return jsonify({"message": "To-Do item saved successfully!"}), 201

if __name__ == '__main__':
    app.run(debug=True)
