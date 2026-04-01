#  Write a program that reads an integer value and prints “leap year” or “not a leap year”.

# Take year input from user
year = int(input("Enter a year: "))

# Check leap year condition
if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):

    # If condition is true, it is a leap year
    print("Leap Year")

else:

    # If condition is false, it is not a leap year
    print("Not a Leap Year")