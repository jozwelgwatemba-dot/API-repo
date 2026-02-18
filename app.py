# creating API

from flask import Flask, jsonify, request

app = Flask(__name__)

# fake database (temporary storage)
users = []

# home route
@app.route("/")
def home():
    return jsonify({
        "status": "success",
        "message": "Basic API running"
    }), 200


# GET all users
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify({
        "status": "success",
        "data": users
    }), 200


# POST create user
@app.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()

    if not data or not data.get("name"):
        return jsonify({
            "status": "error",
            "message": "Name is required"
        }), 400

    new_user = {
        "id": len(users) + 1,
        "name": data["name"]
    }

    users.append(new_user)

    return jsonify({
        "status": "success",
        "data": new_user
    }), 201


# DELETE user
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    global users
    users = [user for user in users if user["id"] != user_id]

    return jsonify({
        "status": "success",
        "message": "User deleted"
    }), 200


if __name__ == '__main__':
    app.run(debug=True)
