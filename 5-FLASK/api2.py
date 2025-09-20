from flask import Flask, jsonify, request
 
app = Flask(__name__)

items = [
    {'id': 1, 'name': 'item one', 'description': 'This is item one.'},
    {'id': 2, 'name': 'item two', 'description': 'This is item two.'}
]


if __name__ == '__main__':
    app.run(debug=True)