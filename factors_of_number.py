# Program to find and print all factors of a number

# Take input from user
num = int(input("Enter a number: "))

# Print heading
print("Factors of", num, "are:")

# Loop from 1 to the number
for i in range(1, num + 1):

    # Check if i is a factor of num
    if num % i == 0:

        # Print the factor
        print(i, end=" ")