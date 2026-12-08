paid = True
stock = 0
if paid:
    if stock > 0:
        print("Отправляем")
    else:
        print("Ждём товар")
else:
    print("Ждём оплату")
