# function in python
# is a modular programming in python
# user defined modules in python
# built in modules in python
# import math
# print(math.sqrt(16))
# from math import sqrt
# print(sqrt(16))
# from math import sqrt as s
# print(s(16))  
# import math as m
# print(m.sqrt(16))
# def function_name(parameters):
#     # function body
#     return value
def sharafat():
    select=input("what do you want to use? \n1. atmachine \n2. curency \n3. nothing ")
    if select=="atmachine":
        balance=10000
        print(f"Your balance is {balance}")
        withdraw=int(input("Enter amount to withdraw:"))
        if withdraw<=balance:
            balance=balance-withdraw
            print(f"Your new balance is {balance}")
        else:
            print("Insufficient funds")
    elif select=="curency":
        amount=int(input("Enter amount in PKR:"))
        usd=amount/150
        euro=amount/160
        egypt=amount/10
        gbp=amount/200
        jpy=amount/1.5
        aud=amount/100
        cad=amount/120
        chf=amount/140
        cny=amount/20
        inr=amount/2
        rub=amount/2.5
        sar=amount/40
        print(f"Your amount in USD is {usd}")
        print(f"Your amount in Euro is {euro}")
        print(f"Your amount in Egypt is {egypt}")
        print(f"Your amount in GBP is {gbp}")
        print(f"Your amount in JPY is {jpy}")
        print(f"Your amount in AUD is {aud}")
        print(f"Your amount in CAD is {cad}")
        print(f"Your amount in CHF is {chf}")
        print(f"Your amount in CNY is {cny}")
        print(f"Your amount in INR is {inr}")
        print(f"Your amount in RUB is {rub}")
        print(f"Your amount in SAR is {sar}") 
    else:
        print("Thank you for using our services")