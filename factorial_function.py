# Program to calculate factorial of a number

# Define function to calculate factorial
def factorial(n):

    # Initialize factorial value
    fact = 1
    
    # Loop from 1 to n
    for i in range(1, n + 1):

        # Multiply current value to factorial
        fact *= i
        
    # Return factorial result
    return fact

# Take input from user
num = int(input("Enter a number: "))

# Print the factorial
print("Factorial =", factorial(num))