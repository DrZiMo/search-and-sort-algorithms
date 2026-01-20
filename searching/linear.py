def linear_search(arr, target):
    # Loop through the array using index
    for i in range(len(arr)):

        # Print current element being checked (optional trace)
        print("Checking:", arr[i])

        # If the current element matches the target → return index
        if arr[i] == target:
            return i

    # If the loop finishes with no match → return -1 (not found)
    return -1


# Example array
numbers = [4, 7, 1, 9, 3]

# Search for number 9
result = linear_search(numbers, 9)

# Print result
print("Target found at index:", result)