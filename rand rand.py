# import random
# a=random.randint(1, 10)
# while(True):
#     b=int(input("Guess the number between 1 to 10: "))
#     if (a==b):
#         print("Correct! You won!")
#         break
#     else:
#         diff=a-b
#         if(diff>=5):
#             print("You are too long")
#         elif(diff>=4 and diff<=2):
#             print("You are too close.")
#         elif(diff<=2):
#             print("you are close")

import random
b = ["Head","Tail"]
a = random.choice(b).lower()
c = input("Choose Head or Tail :").lower()
if(a==c):
    choice=input("Congrats you won the toss,\nEnter your choice :")
else:
    g=["Bat","Ball"]
    sys_choice=random.choice(g)
    print(f"---Opponent has choosen {sys_choice}---")