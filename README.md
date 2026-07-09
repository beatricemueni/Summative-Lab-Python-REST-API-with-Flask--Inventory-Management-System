# Python REST API with Flask - Inventory Management System

## Description

This project is a simple Inventory Management System built using Python and Flask. It allows users to manage products through REST API endpoints. A command-line interface (CLI) is also included to make it easy to interact with the API. The project also uses the OpenFoodFacts API to search for products by name.

## Features

- View all inventory items
- View a single inventory item
- Add a new inventory item
- Update an item's price or stock
- Delete an inventory item
- Search for a product using the OpenFoodFacts API
- Unit tests for the API

## Technologies Used

- Python
- Flask
- Requests
- unittest
- OpenFoodFacts API

## Project Structure

```
Python-REST-API/
│── app.py
│── cli.py
│── test_app.py
│── requirements.txt
│── README.md
│── venv/
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /inventory | Get all inventory items |
| GET | /inventory/<id> | Get one inventory item |
| POST | /inventory | Add a new inventory item |
| PATCH | /inventory/<id> | Update an inventory item |
| DELETE | /inventory/<id> | Delete an inventory item |
| GET | /find/<product_name> | Search for a product |

## Running the Project

Start the Flask server:

```bash
python app.py
```

Open another terminal and run the CLI:

```bash
python cli.py
```

Run the tests:

```bash
python test_app.py
```

## Sample Product

```json
{
    "id": 1,
    "name": "Milk",
    "price": 120,
    "stock": 20
}
```
