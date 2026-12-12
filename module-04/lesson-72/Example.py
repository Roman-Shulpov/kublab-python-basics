async def value(n):
    return n + 1
async def main():
    return await value(4)
try:
    main().send(None)
except StopIteration as done:
    print(done.value)
