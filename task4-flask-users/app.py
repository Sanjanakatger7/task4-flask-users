from flask import Flask, request, jsonify, url_for

app = Flask(__name__)

# In-memory storage (dictionary keyed by int id)
users = {}
_next_id = 1

def _get_next_id():
    global _next_id
    nid = _next_id
    _next_id += 1
    return nid

@app.route("/")
def index():
    return jsonify({"message": "User API — use /users endpoints"})

# GET /users  -> list all users
@app.route("/users", methods=["GET"])
def list_users():
    # return a list of user objects
    return jsonify(list(users.values())), 200

# GET /users/<id> -> get specific user
@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    user = users.get(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    return jsonify(user), 200

# POST /users -> create user (expects JSON {name, email})
@app.route("/users", methods=["POST"])
def create_user():
    if not request.is_json:
        return jsonify({"error": "Request must be JSON"}), 400
    data = request.get_json()
    name = data.get("name")
    email = data.get("email")
    if not name or not email:
        return jsonify({"error": "'name' and 'email' are required"}), 400

    user_id = _get_next_id()
    user = {"id": user_id, "name": name, "email": email}
    users[user_id] = user

    resp = jsonify(user)
    resp.status_code = 201
    # Location header to the new resource (relative)
    resp.headers["Location"] = url_for("get_user", user_id=user_id)
    return resp

# PUT /users/<id> -> update user (partial or full)
@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    if not request.is_json:
        return jsonify({"error": "Request must be JSON"}), 400
    user = users.get(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    data = request.get_json()
    # permissive update: use existing values if not provided
    user["name"] = data.get("name", user["name"])
    user["email"] = data.get("email", user["email"])
    users[user_id] = user
    return jsonify(user), 200

# DELETE /users/<id> -> delete user
@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404
    del users[user_id]
    # 204 No Content on success
    return "", 204

if __name__ == "__main__":
    # debug=True helps during development
    app.run(debug=True, host="0.0.0.0", port=5000)
