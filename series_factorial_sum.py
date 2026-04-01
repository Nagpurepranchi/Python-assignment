#  Write a function that takes an integer ‘n’ as input and calculates the value of 1 + 1/1! + 1/2! + 1/3! + ... + 1/n

# Define function to calculate series sum
def series_sum(n):

    # Initialize total with first term (1)
    total = 1

    # Initialize factorial value
    fact = 1  

    # Loop from 1 to n
    for i in range(1, n + 1):

        # Calculate factorial of i
        fact *= i        

        # Add term (1 / i!) to total
        total += 1 / fact

    # Return final sum
    return total

# Take input from user
n = int(input("Enter value of n: "))

# Print the result
print("Sum =", series_sum(n))