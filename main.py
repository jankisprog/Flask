from flask import Flask, request, jsonify
from entities.list_entity import load_list_entities


app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"


@app.route("/lists")
def fetch_lists():
    # Get optional customerId from query string, e.g. /lists?customerId=255
    customer_id = request.args.get("customerId", type=int)
    folder_id = request.args.get("folderId", type=int)
    lists = None

    if folder_id is not None:
        lists = get_folder_lists(folder_id)
    else:
        lists = get_lists(customer_id)

    resp = jsonify(lists)

    resp.headers["Access-Control-Allow-Origin"] = "http://localhost:4200"
    resp.headers["Access-Control-Allow-Headers"] = "Content-Type"
    resp.headers["Access-Control-Allow-Methods"] = "GET,OPTIONS"

    return resp


def get_lists(customer_id: int | None = None):

    lists = load_list_entities("lists.json")
    if customer_id is not None:
        lists = [lst for lst in lists if lst.customerId == customer_id]
    return {"lists": [lst.to_dict() for lst in lists]}

def get_folder_lists(folder_id: int) :
    lists = load_list_entities("lists.json")
    lists = [lst for lst in lists if lst.customerId == 255 and lst.folderName == ""]
    return {"lists": [lst.to_dict() for lst in lists]}

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)