class Pickup:
    def cost(self):
        return 0

class Delivery:
    def cost(self):
        return 200

for method in [Pickup(), Delivery()]:
    print(method.cost())
