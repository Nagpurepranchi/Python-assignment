# Program to find the largest among three numbers

# Take first number input from user
a = int(input("Enter first number: "))

# Take second number input from user
b = int(input("Enter second number: "))

# Take third number input from user
c = int(input("Enter third number: "))

# Check if 'a' is the largest
if a >= b and a >= c:

    # If true, print a as largest
    print("Largest number is:", a)

# Check if 'b' is the largest
elif b >= a and b >= c:

    # If true, print b as largest
    print("Largest number is:", b)

else:

    # Otherwise, c is the largest
    print("Largest number is:", c)