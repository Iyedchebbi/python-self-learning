class Person :
    def __init__(self,name):
        self.name=name
    def talk(self):
        print("Hello, my name is " + self.name)


person= Person("ahmed")
person.talk()

person2 = Person("sara")
person2.talk()