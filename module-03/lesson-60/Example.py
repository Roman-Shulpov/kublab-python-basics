def double(func):
    return lambda x: func(x) * 2
@double
def value(x):
    return x + 1
print(value(3))
