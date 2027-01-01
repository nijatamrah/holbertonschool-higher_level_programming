#!/usr/bin/python3
import random
number = random.randint(-10000, 10000)
if number < 0:
    number_son_reqem=-(-number%10)
    if number_son_reqem<6 and number_son_reqem!= 0:
        print(f"Last digit of {number} is {number_son_reqem} and is less than 6 and not 0")
    elif number_son_reqem > 5:
        print(f"Last digit of {number} is {number_son_reqem} and is greater than 5")
    else:
        print(f"Last digit of {number} is {number_son_reqem} and is 0")

elif number>0:
    number_son_reqem=number%10
    if number_son_reqem < 6 and number_son_reqem != 0:
        print(f"Last digit of {number} is {number_son_reqem} and is less than 6 and not 0")
    elif number_son_reqem > 5:
        print(f"Last digit of {number} is {number_son_reqem} and is greater than 5")
    else:
        print(f"Last digit of {number} is {number_son_reqem} and is 0")
else:
    print(f"Last digit of {number} is 0 and is 0")
    