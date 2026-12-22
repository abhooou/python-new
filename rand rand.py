import random
a=random.randint(1, 10)
b=int(input("Guess the number between 1 to 10: "))
if b == a:
    print("Correct! You won!")
elif abs(b - a) <= 2:
    print("Wrong answer! You are too close.")
else:
    print("Wrong answer!")