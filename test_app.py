import unittest
from app import app


class InventoryTest(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()
        self.client.testing = True

    def test_home(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_get_inventory(self):
        response = self.client.get("/inventory")
        self.assertEqual(response.status_code, 200)

    def test_get_one_item(self):
        response = self.client.get("/inventory/1")
        self.assertEqual(response.status_code, 200)

    def test_add_item(self):

        new_item = {
            "name": "Sugar",
            "price": 250,
            "stock": 10
        }

        response = self.client.post("/inventory", json=new_item)
        self.assertEqual(response.status_code, 201)

    def test_update_item(self):

        update = {
            "price": 300
        }

        response = self.client.patch("/inventory/1", json=update)
        self.assertEqual(response.status_code, 200)

    def test_delete_item(self):
        response = self.client.delete("/inventory/2")
        self.assertEqual(response.status_code, 200)

    def test_item_not_found(self):
        response = self.client.get("/inventory/100")
        self.assertEqual(response.status_code, 404)


if __name__ == "__main__":
    unittest.main()