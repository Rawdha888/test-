number = int(input("Enter a number: "))

if number == 0:
    print("Zero")
elif number < 0:
    print("Negative number")
elif number % 2 == 0:
    print("Even number")
else:
    print("Odd number")