a = 20
b = 5
print(a)
print(b)
print("add",a+b)
print("sub",a-b)
print("mulit",a*b)
print("div",a/b)
print("modulus",a%b)
print("floor Division",a // b)
print("exponent",a**b)

#largest number amoung 3
a = int(input())
b = int(input())
c = int(input())
if (a > b and a > c):
    print(a, "is greatest")
elif(b > a and b > c):
    print(b,"is greatest")
else:
    print(c,"is greatest")

#quotient and reminder
a = 70
b  = 6
print("with decimal:",a/b)
print("without decimal:",a//b)
print("remainder:",a%b)

#rev'ders the digt
a =12345
print(int(str(a)[::-1]))

for i in range(a,1,-1):
    print(i,end="")