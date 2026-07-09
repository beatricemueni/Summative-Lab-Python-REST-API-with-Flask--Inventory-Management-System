from flask import Flask, jsonify, request
import requests

app = Flask(__name__)

# Temporary inventory
inventory = [
    {
        "id": 1,
        "name": "Milk",
        "price": 120,
        "stock": 20
    },
    {
        "id": 2,
        "name": "Bread",
        "price": 80,
        "stock": 15
    }
]

# Home page
@app.route("/")
def home():
    return "Welcome to the Inventory Management System"

# View all products
@app.route("/inventory", methods=["GET"])
def get_inventory():
    return jsonify(inventory)

# View one product
@app.route("/inventory/<int:id>", methods=["GET"])
def get_item(id):

    for item in inventory:
        if item["id"] == id:
            return jsonify(item)

    return jsonify({"message": "Item not found"}), 404

# Add a product
@app.route("/inventory", methods=["POST"])
def add_item():

    data = request.get_json()

    if not data:
        return jsonify({"message": "No data received"}), 400

    new_item = {
        "id": len(inventory) + 1,
        "name": data["name"],
        "price": data["price"],
        "stock": data["stock"]
    }

    inventory.append(new_item)

    return jsonify(new_item), 201

# Update a product
@app.route("/inventory/<int:id>", methods=["PATCH"])
def update_item(id):

    data = request.get_json()

    for item in inventory:

        if item["id"] == id:

            if "price" in data:
                item["price"] = data["price"]

            if "stock" in data:
                item["stock"] = data["stock"]

            return jsonify(item)

    return jsonify({"message": "Item not found"}), 404

# Delete a product
@app.route("/inventory/<int:id>", methods=["DELETE"])
def delete_item(id):

    for item in inventory:
        if item["id"] == id:
            inventory.remove(item)
            return jsonify({"message": "Product deleted"})

    return jsonify({"message": "Item not found"}), 404

# Find product by name
@app.route("/find/<product_name>", methods=["GET"])
def find_product(product_name):

    url = f"https://world.openfoodfacts.org/cgi/search.pl?search_terms={product_name}&search_simple=1&action=process&json=1"

    response = requests.get(url)

    if response.status_code == 200:

        data = response.json()

        if data["count"] > 0:

            product = data["products"][0]

            return jsonify({
                "name": product.get("product_name", "Unknown"),
                "brand": product.get("brands", "Unknown")
            })

    return jsonify({"message": "Product not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)