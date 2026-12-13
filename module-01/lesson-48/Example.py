class Animal:
    def sound(self):
        return '...'

class Cat(Animal):
    def sound(self):
        return 'meow'

print(Cat().sound())
