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

#------------HEAD OR TAIL---------------

# import random
# b = ["Head","Tail"]
# a = random.choice(b).lower()
# c = input("Choose Head or Tail :").lower()
# if(a==c):
#     choice=input("Congrats you won the toss,\nEnter your choice :")
# else:
#     g=["Bat","Ball"]
#     sys_choice=random.choice(g)
#     print(f"---Opponent has choosen {sys_choice}---")

#---------------ATM MACHINE----------------

# balance = 4000
# while (True):
#         print("/n ----ATM OPTIONS-----")
#         print("1. BALANCE ENQUIRES")
#         print("2. WITHDRAW")
#         print("3. DEPOSIT")
#         print("4. EXIT")

#         choice = int(input("ENTER YOUR CHOICE:"))
#         if choice == 1:
#            print("YOUR BALANCE IS",balance)
#         elif choice == 2:
#             amount = int(input("ENTER YOUR WITHDRAWAL AMOUNT:"))
#             if amount<=balance:
#                  balance = balance - amount
#                  print("WITHDRAWAL SUCCESS")
#                  print("REMAINING BALANCE IS",balance)
#             else:
#                  print("INSUFFICIENT BALANCE")
#         elif choice == 3:
#              amount = int(input("ENTER YOUR DEPOSIT AMOUNT :"))
#              balance = balance + amount
#              print("DEPOSIT SUCCESSFULLY")
#              print("UPDATED BALANCE IS",balance)
#         elif choice == 4:
#              print("---THANK YOU FOR USING ATM---")
#              break
#         else:
#              print("###-----INVALID OPTION-----###")

#---------ELECTRICITY BILL--------------

units = int(input("ENTER YOUR ELECTRICITY UNITS:"))
if(units<=100):
    bill=units * 1.5
elif(units<=200):
    bill=(units *1.5) + (units *2.5)
elif(units<=300):
    bill=(units *1.5) + (units *2.5) + (units *4)
else:
    bill=(units *1.5) + (units *2.5) + (units *4) + (units -300)*6
print("YOUR ELECTRICITY BILL AMOUNT IS",bill)
