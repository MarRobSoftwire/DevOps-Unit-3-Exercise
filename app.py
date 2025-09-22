from flask import Flask, request

app = Flask(__name__)

things = [{ "id": 1, "data": { "value": 200 } }]

@app.route("/items", methods=['GET', 'POST'])
def allItems():
    global things
    if request.method == 'GET':
        return things
    elif request.method == 'POST':
        things.append({ "id": len(things) + 1, "data": request.form})
        return things[-1], 201
        


@app.route("/items/<itemId>", methods=['GET', 'PUT', 'DELETE'])
def itemById(itemId):
    global things
    filteredThings = [t for t in things if t["id"] == int(itemId)]
    if (len(filteredThings) == 0):
            return "Thing not found", 404
    if request.method == 'GET':
        return filteredThings[0]["data"]
    elif request.method == 'PUT':
        i = things.index(filteredThings[0])
        things = [{ "id": int(itemId), "data": request.form } if t["id"] == int(itemId) else t for t in things ]
        return things[i]["data"]
    elif request.method == 'DELETE':
         things.remove(filteredThings[0])
         return {}, 204
