import requests

BASE_URL = "http://127.0.0.1:5000"

while True:

    print("\nInventory Management")
    print("1. View all items")
    print("2. View one item")
    print("3. Add item")
    print("4. Update item")
    print("5. Delete item")
    print("6. Find product")
    print("7. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        response = requests.get(BASE_URL + "/inventory")
        print(response.json())

    elif choice == "2":
        item_id = input("Enter item ID: ")
        response = requests.get(BASE_URL + "/inventory/" + item_id)
        print(response.json())

    elif choice == "3":
        name = input("Enter product name: ")
        price = float(input("Enter price: "))
        stock = int(input("Enter stock: "))

        item = {
            "name": name,
            "price": price,
            "stock": stock
        }

        response = requests.post(BASE_URL + "/inventory", json=item)
        print(response.json())

    elif choice == "4":
        item_id = input("Enter item ID: ")

        price = float(input("Enter new price: "))
        stock = int(input("Enter new stock: "))

        update = {
            "price": price,
            "stock": stock
        }

        response = requests.patch(BASE_URL + "/inventory/" + item_id, json=update)
        print(response.json())

    elif choice == "5":
        item_id = input("Enter item ID: ")

        response = requests.delete(BASE_URL + "/inventory/" + item_id)
        print(response.json())

    elif choice == "6":
        product_name = input("Enter product name: ")

        response = requests.get(BASE_URL + "/find/" + product_name)
        print(response.json())

    elif choice == "7":
        print("Program closed.")
        break

    else:
        print("Invalid choice.")