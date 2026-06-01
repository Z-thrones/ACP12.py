try:
    age1 = int(input("Enter your age: "))
    if age1 == 0:
        print("Your age can't be zero here")
except ValueError:
    print("You didnt enter a number")
if age1 % 2 == 0:
    print("Your age is even")
else:
    print("Your AGE IS odd")