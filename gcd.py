a = int(input("enter the number:"))
b = int(input("enter the number:"))
while b != 0:
    r = a % b
    a = b
    b = r
    print("the gcd is",a)
