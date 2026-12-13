class Square:
    def area(self):
        return 9

class Rectangle:
    def area(self):
        return 8

for shape in [Square(), Rectangle()]:
    print(shape.area())
