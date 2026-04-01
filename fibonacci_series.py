# Program to print Fibonacci series up to n terms

# Take input from user
n = int(input("Enter number of terms: "))

# Initialize first two terms
a, b = 0, 1

# Print heading
print("Fibonacci Series:")

# Loop to generate Fibonacci series
for i in range(n):

    # Print current term
    print(a, end=" ")

    # Update values for next terms
    a, b = b, a + b