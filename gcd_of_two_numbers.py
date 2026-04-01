# Program to find GCD (Greatest Common Divisor) of two numbers

# Define function to calculate GCD using Euclidean algorithm
def gcd(a, b):

    # Loop until second number becomes 0
    while b != 0:

        # Update values of a and b
        a, b = b, a % b

    # Return GCD
    return a

# Take first number input from user
num1 = int(input("Enter first number: "))

# Take second number input from user
num2 = int(input("Enter second number: "))

# Print the GCD result
print("GCD is:", gcd(num1, num2))