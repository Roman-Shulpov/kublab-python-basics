expenses = [{'category': 'food', 'amount': 30}]
totals = {}
for item in expenses:
    key = item['category']
    totals[key] = totals.get(key, 0) + item['amount']
print(totals['food'])
