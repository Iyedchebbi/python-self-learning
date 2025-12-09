try : 
    age = int(input("give me your age: ")) 
    income= 20000
    risk = income / age
    print(risk)
except ValueError :
    print("Invalid input. Please enter a valid integer for your age.")
except ZeroDivisionError :
    print("Age cannot be zero. Please enter a valid age.")