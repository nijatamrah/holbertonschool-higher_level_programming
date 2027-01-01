eded=int(input("reqem daxil ele : "))
if eded < 0:
    x=-eded
    eded_son_reqem=x%10
    if eded_son_reqem<6 and eded_son_reqem!= 0:
        print(f"Last digit of {eded} is {eded_son_reqem} and is less than 6 and not 0")
    elif eded_son_reqem > 5:
        print(f"Last digit of {eded} is {eded_son_reqem} and is greater than 5")
    else:
        print(f"Last digit of {eded} is {eded_son_reqem} and is 0")

elif eded>0:
    eded_son_reqem=eded%10
    if eded_son_reqem < 6 and eded_son_reqem != 0:
        print(f"Last digit of {eded} is {eded_son_reqem} and is less than 6 and not 0")
    elif eded_son_reqem > 5:
        print(f"Last digit of {eded} is {eded_son_reqem} and is greater than 5")
    else:
        print(f"Last digit of {eded} is {eded_son_reqem} and is 0")
else:
    print(f"Last digit of {eded} is 0 and is 0")
    