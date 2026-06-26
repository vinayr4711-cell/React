a = input("Enter first value: ")
b = input("Enter second value: ")

if b > a:
    print(b, "is greater than", a)
elif a == b:
    print(a, "and", b, "are equal")
else:
    print(b, "is lesser than", a)