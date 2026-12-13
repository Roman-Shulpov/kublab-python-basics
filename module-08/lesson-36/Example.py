from io import StringIO
with StringIO('чай\nкофе\n') as file:
    for line in file:
        print(line.strip())
