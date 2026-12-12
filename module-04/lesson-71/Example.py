async def value():
    return 42
try:
    value().send(None)
except StopIteration as done:
    print(done.value)
