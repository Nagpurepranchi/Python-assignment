# Program to perform Bubble Sort, Selection Sort, and Insertion Sort

# Define function for Bubble Sort
def bubble_sort(arr):

    # Get length of list
    n = len(arr)

    # Traverse through all elements
    for i in range(n):

        # Last i elements are already sorted
        for j in range(0, n - i - 1):

            # Swap if current element is greater than next
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    # Return sorted list
    return arr


# Define function for Selection Sort
def selection_sort(arr):

    # Get length of list
    n = len(arr)

    # Traverse through list
    for i in range(n):

        # Assume current index as minimum
        min_index = i

        # Find index of minimum element
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        # Swap current element with minimum element
        arr[i], arr[min_index] = arr[min_index], arr[i]

    # Return sorted list
    return arr


# Define function for Insertion Sort
def insertion_sort(arr):

    # Traverse from second element
    for i in range(1, len(arr)):

        # Store current element
        key = arr[i]

        # Initialize previous index
        j = i - 1

        # Shift elements greater than key to one position ahead
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        # Place key at correct position
        arr[j + 1] = key

    # Return sorted list
    return arr


# Take list input from user
arr = list(map(int, input("Enter list elements: ").split()))

# Print original list
print("Original List:", arr)

# Print sorted list using Bubble Sort
print("Bubble Sort:", bubble_sort(arr.copy()))

# Print sorted list using Selection Sort
print("Selection Sort:", selection_sort(arr.copy()))

# Print sorted list using Insertion Sort
print("Insertion Sort:", insertion_sort(arr.copy()))