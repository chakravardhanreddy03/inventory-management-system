from models.product import Product
import os

FILE_PATH = "data/products.txt"


def load_products():
    products = []

    if not os.path.exists(FILE_PATH):
        return products

    with open(FILE_PATH, "r") as file:
        for line in file:
            if line.strip():
                product = Product.from_file(line)
                if product:
                    products.append(product)

    return products


def save_products(products):
    with open(FILE_PATH, "w") as file:
        for product in products:
            file.write(product.to_file() + "\n")