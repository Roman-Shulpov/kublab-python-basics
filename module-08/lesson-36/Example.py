try:
    count = int(input())
except ValueError:
    print("Не число")
else:
    print(count * 2)
