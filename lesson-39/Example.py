import json
order = {"name": "Руль", "price": 500}
with open('order.json', 'w', encoding='utf-8') as file:
    json.dump(order, file, ensure_ascii=False)
with open('order.json', encoding='utf-8') as file:
    restored = json.load(file)
print(restored['price'])
