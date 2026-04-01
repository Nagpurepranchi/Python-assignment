
    print("Linear Search: Not Found")

# Binary Search (sorting required)
arr.sort()
result2 = binary_search(arr, key)
if result2 != -1:
    print("Binary Search: Found at index", result2)
else:
    print("Binary Search: Not Found")