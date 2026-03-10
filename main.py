#using a try and expect
try:
    number = int(input("Enter a number"))
    print("This number entered is", number)
#using value error
except ValueError as ex:
    print("Exceprion:", ex)