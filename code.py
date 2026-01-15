my_list = [64, 34, 25, 12, 22, 11, 90]

def bubble_sort(arr):
    """
    Sorts a list of elements using the bubble sort algorithm.

    Args:
        arr: The list of elements to be sorted.
    """
    n = len(arr)
    # Traverse through all array elements
    for i in range(n):
        # Last i elements are already in place
        for j in range(0, n - i - 1):
            # Traverse the array from 0 to n-i-1
            # Swap if the element found is greater than the next element
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

# Print the original list
print(f"Original list: {my_list}")

# Sort the list using the bubble sort function
bubble_sort(my_list)

# Print the sorted list
print(f"Sorted list: {my_list}")