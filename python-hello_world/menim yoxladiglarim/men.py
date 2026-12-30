"""s = "SalasPy thon"
a = "123"
print(s.replace("s","m"))
print(s.capitalize())
print(s.count("a"))
print(s.find("Py"))
print(s.isalpha())

a="Vusal"
b="Huseynov"

print("Salam, {} {}" .format(a,b))






a = "398"
b=int(a)
print(b,type(b))
print(a,type(a))
print(float(a),type(a))

a = input("Adini daxil et qaqa: ")
print("Salam, {}".format(a))
print(f"Salam, {a}")



a=int(input("Eded daxil et: "))
print(a**2)


x = 3.1415926
for digits in (2, 3, 4):
    print(f"{x:.{digits}f}")



print("%03f" % 7)


#Program 1
soz=input("Qaqa sen sozu yaz gor men nagaracam: ")
i=len(soz)
n=0
while n<i:
    print(f"{n}. {soz[n]}")
    n+=1


#Program 2
*
**
***
****
*****
n=int(input("Reqem yaz: "))
i="*" 
c=1
while c<=n:
    print(i)
    i=i

# yaza bilmedim 





# Program 3
#Faktorial meselesi

n=int(input("Ededi daxil etki faktorial alaq: "))
hasil=1
for i in range (1,n+1):
    hasil*=i
print(hasil)

#yaza bildim 


# Program 3 un advanced formasi
davam=True
while davam:
    n=int(input("Ededi daxil etki faktorial alaq: "))
    hasil=1
    for i in range (1,n+1):
        hasil*=i
    print(hasil)
    a=input("Davam edekmi? (Yes/No) : ")
    if a.lower()== "no":
        davam=False
    else:
        davam=True



# Program 4 eded sadedir ya murekkeb
n=int(input("Eded daxil et baxag gorek sadedir ya murekkeb: "))
eded="sade"
for i in range (2,n):
    if n==0:
        eded="ne sade ne murekkeb"
    elif n % i == 0:
        eded="murekkeb"
    else:
        eded="sade"
print(eded)


"""

