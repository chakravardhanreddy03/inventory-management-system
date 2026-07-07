import unittest
from models.product import Product


class TestProduct(unittest.TestCase):

    def test_product_creation(self):
        product = Product("101", "Laptop", 50000, 10, "Electronics")

        self.assertEqual(product.product_id, "101")
        self.assertEqual(product.name, "Laptop")
        self.assertEqual(product.price, 50000)
        self.assertEqual(product.quantity, 10)
        self.assertEqual(product.category, "Electronics")


if __name__ == "__main__":
    unittest.main()