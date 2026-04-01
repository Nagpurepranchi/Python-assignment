"""Write a program that takes a positive integer n and then produces n lines of output shown as follows. For example enter
a size: 5
*
**
***
****
*****"""

# Take size input from user
n = int(input("Enter size: "))

# Loop from 1 to n
for i in range(1, n + 1):

    # Print i number of stars in each row
    print("*" * i)
