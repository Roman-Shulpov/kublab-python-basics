stock = {"BMX": 4, "KUB": 2}
stock["BMX"] = 5
print(stock.get("BMX", 0))
print(stock.get("NEW", 0))
