# import random
# numbers = ['john', 'paul', 'george', 'ringo']
# print(random.choice(numbers))

##exercice 1
# import random


# class Point :
#     def __init__(self,x,y):
#         self.x = x
#         self.y = y
#     def show(self):
#         print(f"({self.x}, {self.y})")    


# x = random.randint(0,10)
# y = random.randint(0,10)
# point1 = Point(x,y)
# point1.show()   

##exercice 2

import random


class Dice:
    def roll(self):
        first = random.randint(1,6)
        second = random.randint(1,6)
        return (first, second)
    

dice = Dice()
result = dice.roll()
print(result)