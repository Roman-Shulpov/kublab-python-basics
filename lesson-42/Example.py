class Order:
    def pay(self):
        self.status = "paid"

order = Order()
order.status = "new"
order.pay()
print(order.status)
