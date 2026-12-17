import json
from flask import Flask, jsonify

app = Flask(__name__)

# Home route (ताकि मुख्य लिंक पर 404 एरर न आए)
@app.route('/', methods=['GET'])
def home():
    return "Server is running! Visit /api to get the JSON list."

# API route जो data.json से डेटा पढ़कर भेजेगा
@app.route('/api/', methods=['GET'])
def get_api_data():
    try:
        
        f=open('data.json', 'r')
        data = json.load(f)
        f.close()
        return jsonify(data)
    except FileNotFoundError:
        return jsonify({"error": "data.json file not found."}), 404
    except json.JSONDecodeError:
        return jsonify({"error": "Invalid JSON format in data.json"}), 500

if __name__ == '__main__':
    app.run(debug=True)
