class Order:
    def __init__(self, price):
        self._price = price
    def total(self):
        return self._price

class ExpressOrder(Order):
    def total(self):
        return super().total() + 100

print(ExpressOrder(500).total())
