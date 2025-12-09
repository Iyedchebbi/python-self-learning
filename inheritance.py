class Mammal:
    def walk(self):
        print("walk.")


class Dog(Mammal):
    def bark(self):
        print("bark.")


class Cat(Mammal):
    def meow(self):
        print("meow.")


dog1 = Dog()
dog1.walk()  # Output: walk.
dog1.bark()  # Output: bark.

cat1 = Cat()
cat1.walk()  # Output: walk.
cat1.meow()  # Output: meow.