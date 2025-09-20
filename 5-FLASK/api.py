# Put and Delete - HTTP work
# Working with API's - Json

from flask import Flask, jsonify, request

app = Flask(__name__)


# Initial Data in my to do list
items = [
    {'id': 1, 'name': 'item one', 'description': 'This is item one.'},
    {'id': 2, 'name': 'item two', 'description': 'This is item two.'}
]

@app.route('/')
def home():
    return "WELCOME to this TO DO list app"

# Get : Retrieve this items
@app.route('/items',method=['GET'])
def get_item():
    return jsonify(items)

# get : Retrieve a specific item by Id
@app.route('/item/<int:item_id>',method=['GET'])
def get_item(item_id):
    item = next((item for item in items if item["id"]==item_id),None)
    if item is None:
        return jsonify({"Error"})
    return jsonify(item)




if __name__=="__main__":
    app.run(debug=True)