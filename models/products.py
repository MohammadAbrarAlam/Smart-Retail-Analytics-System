class Product:
    def __init__(self, name, url):
        self.name = name
        self.url = url
        self.price = None

    def update_price(self, price):
        self.price = price

    def get_info(self):
        return {
            "ProductName": self.name,
            "Price": self.price
        }
