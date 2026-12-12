class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

item = Product('tea', 80)
print(item.name, item.price)
