# Program to perform Linear Search and Binary Search on a list

# Define function for Linear Search
def linear_search(arr, key):

    # Traverse through the list
    for i in range(len(arr)):

        # Check if current element matches key
        if arr[i] == key:
            return i

    # Return -1 if not found
    return -1


# Define function for Binary Search (list must be sorted)
def binary_search(arr, key):

    # Initialize low and high index
    low = 0
    high = len(arr) - 1

    # Loop until low is less than or equal to high
    while low <= high:

        # Find middle index
        mid = (low + high) // 2

        # Check if middle element is key
        if arr[mid] == key:
            return mid

        # If key is greater, ignore left half
        elif arr[mid] < key:
            low = mid + 1

        # If key is smaller, ignore right half
        else:
            high = mid - 1

    # Return -1 if not found
    return -1


# Take list input from user
arr = list(map(int, input("Enter list elements (space separated): ").split()))

# Take element to search
key = int(input("Enter element to search: "))

# Perform Linear Search
result1 = linear_search(arr, key)

# Check result of Linear Search
if result1 != -1:
    print("Linear Search: Found at index", result1)
else:
    print("Linear Search: Not Found")

# Sort list for Binary Search
arr.sort()

# Perform Binary Search
result2 = binary_search(arr, key)

# Check result of Binary Search
if result2 != -1:
    print("Binary Search: Found at index", result2)
else:
    print("Binary Search: Not Found")