rate = 2

def calculate(value):
    rate = 3  # локальное имя
    return value * rate

print(calculate(4), rate)
