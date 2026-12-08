def receipt(total):
    if total >= 300:
        return total - 20
    return total

print(receipt(280))
print(receipt(300))
