def total(a, b):
    return a + b
for a, b, expected in [(1, 2, 3), (0, 0, 0)]:
    assert total(a, b) == expected
print("OK")
