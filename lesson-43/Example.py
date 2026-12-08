class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

item = Product("Руль", 500)
print(f"{item.name}: {item.price}")
