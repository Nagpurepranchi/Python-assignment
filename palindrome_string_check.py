# Program to check whether a string is a palindrome or not

# Define function to check palindrome
def is_palindrome(s):
    
    # Convert string to lowercase
    s = s.lower()
    
    # Check if string is same as its reverse
    if s == s[::-1]:
        return "Palindrome"
    else:
        return "Not a Palindrome"

# Take input from user
text = input("Enter a string: ")

# Print the result
print(is_palindrome(text))