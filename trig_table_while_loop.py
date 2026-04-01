# Using while loop, produce a table of sins, cosines and tangents. Make a variable x in range from 0 to 10 in steps of 0.2.
# For each value of x, print the value of sin(x), cos(x) and tan(x).

# Import math module for trigonometric functions
import math

# Initialize value of x
x = 0.0

# Print table heading
print("x\t sin(x)\t cos(x)\t tan(x)")

# Loop until x is less than or equal to 10
while x <= 10:

    # Calculate sin(x)
    sin_x = math.sin(x)

    # Calculate cos(x)
    cos_x = math.cos(x)

    # Check to avoid division error in tan(x)
    if cos_x != 0:
        tan_x = math.tan(x)
    else:
        tan_x = "undefined"

    # Print values in tabular format
    print(round(x,1), "\t", round(sin_x,4), "\t", round(cos_x,4), "\t", tan_x)

    # Increase x by 0.2
    x += 0.2