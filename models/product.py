class Product:
    def __init__(self, product_id, name, price, quantity, category):
        self.product_id = product_id
        self.name = name
        self.price = float(price)
        self.quantity = int(quantity)
        self.category = category

    def to_file(self):
        return f"{self.product_id},{self.name},{self.price},{self.quantity},{self.category}"

    @staticmethod
    def from_file(line):
        data = line.strip().split(",")
        if len(data) != 5:
            return None
        return Product(
            data[0],
            data[1],
            float(data[2]),
            int(data[3]),
            data[4]
        )

    def __str__(self):
        return (
            f"ID: {self.product_id}\n"
            f"Name: {self.name}\n"
            f"Price: ₹{self.price:.2f}\n"
            f"Quantity: {self.quantity}\n"
            f"Category: {self.category}\n"
            f"{'-'*30}"
        )