try:
    num=int(input("Enter a number:   "))
    print(num)
except Exception as ex:
    print("The error is:  ",ex)


print("I am outside the try box")