def binary_search(arr, target):
    left = 0                      # Start of the search range
    right = len(arr) - 1         # End of the search range

    # Continue searching while the range is valid
    while left <= right:
        mid = (left + right) // 2   # Middle index

        print("Checking:", arr[mid]) # Trace: show current middle element

        # If target is found → return its index
        if arr[mid] == target:
            return mid

        # If target is smaller → search the left half
        elif target < arr[mid]:
            right = mid - 1

        # If target is larger → search the right half
        else:
            left = mid + 1

    # If not found in the whole array → return -1
    return -1


# Example sorted array
numbers = [1, 3, 4, 7, 9, 12, 18]

# Search for target 9
result = binary_search(numbers, 9)

# Print result
print("Target found at index:", result)
