class Product:
    def __init__(self, price):
        self.price = price

class Cart:
    def __init__(self):
        self.items = []

    def total(self):
        return sum(item.price for item in self.items)

cart = Cart()
cart.items.append(Product(80))
print(cart.total())
