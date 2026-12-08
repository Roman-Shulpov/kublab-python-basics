with open('log.txt', 'w', encoding='utf-8') as file:
    file.write('start\n')
with open('log.txt', 'a', encoding='utf-8') as file:
    file.write('stop\n')
with open('log.txt', encoding='utf-8') as file:
    print(file.read().strip())
