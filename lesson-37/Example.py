with open('note.txt', 'w', encoding='utf-8') as file:
    file.write('КУБ\n')
with open('note.txt', 'r', encoding='utf-8') as file:
    print(file.read().strip())
