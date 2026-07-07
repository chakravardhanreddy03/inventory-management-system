from models.product import Product
from storage.file_handler import load_products, save_products


class InventoryService:
    def __init__(self):
        self.products = load_products()

    def add_product(self):
        product_id = input("Enter Product ID: ")

        for product in self.products:
            if product.product_id == product_id:
                print("Product ID already exists!")
                return

        name = input("Enter Product Name: ")

        try:
            price = float(input("Enter Price: "))
            quantity = int(input("Enter Quantity: "))
        except ValueError:
            print("Invalid price or quantity!")
            return

        category = input("Enter Category: ")

        new_product = Product(product_id, name, price, quantity, category)
        self.products.append(new_product)
        save_products(self.products)

        print("Product added successfully!")

    def view_products(self):
        if not self.products:
            print("No products available.")
            return

        for product in self.products:
            print(product)

    def search_product(self):
        product_id = input("Enter Product ID to search: ")

        for product in self.products:
            if product.product_id == product_id:
                print(product)
                return

        print("Product not found!")

    def update_product(self):
        product_id = input("Enter Product ID to update: ")

        for product in self.products:
            if product.product_id == product_id:

                product.name = input("Enter New Name: ")

                try:
                    product.price = float(input("Enter New Price: "))
                    product.quantity = int(input("Enter New Quantity: "))
                except ValueError:
                    print("Invalid input!")
                    return

                product.category = input("Enter New Category: ")

                save_products(self.products)
                print("Product updated successfully!")
                return

        print("Product not found!")

    def delete_product(self):
        product_id = input("Enter Product ID to delete: ")

        for product in self.products:
            if product.product_id == product_id:
                self.products.remove(product)
                save_products(self.products)
                print("Product deleted successfully!")
                return

        print("Product not found!")

    def stock_in(self):
        product_id = input("Enter Product ID: ")

        for product in self.products:
            if product.product_id == product_id:
                try:
                    amount = int(input("Enter quantity to add: "))
                except ValueError:
                    print("Invalid quantity!")
                    return

                product.quantity += amount
                save_products(self.products)

                print("Stock updated successfully!")
                return

        print("Product not found!")

    def stock_out(self):
        product_id = input("Enter Product ID: ")

        for product in self.products:
            if product.product_id == product_id:
                try:
                    amount = int(input("Enter quantity to remove: "))
                except ValueError:
                    print("Invalid quantity!")
                    return

                if amount > product.quantity:
                    print("Not enough stock available!")
                    return

                product.quantity -= amount
                save_products(self.products)

                print("Stock updated successfully!")
                return

        print("Product not found!")