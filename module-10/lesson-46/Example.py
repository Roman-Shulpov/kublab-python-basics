class Counter:
    def __init__(self):
        self.value = 0

    def add(self, amount):
        self.value += amount

counter = Counter()
counter.add(3)
print(counter.value)
