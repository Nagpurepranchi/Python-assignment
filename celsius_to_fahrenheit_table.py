# 1.	Using for loop, print a table of Celsius/Fahrenheit equivalences. Let c be the Celsius temperatures ranging from
#  0 to100, for each value of c, print the corresponding Fahrenheit temperature.

# Print the heading of the table
print("Celsius\tFahrenheit")

# Loop through values from 0 to 100
for c in range(0, 101):

    # Convert Celsius value to Fahrenheit
    f = (c * 9/5) + 32

    # Print Celsius and Fahrenheit values
    print(c, "\t", f)