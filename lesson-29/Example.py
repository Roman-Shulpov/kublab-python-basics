stock = {"RPG": 4, "KUB": 2}
stock["RPG"] = 5
print(stock.get("RPG", 0))
print(stock.get("NEW", 0))
