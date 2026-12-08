class Order:
    def __init__(self, price):
        self.price = price
    def total(self):
        return self.price
print(Order(100).total())
