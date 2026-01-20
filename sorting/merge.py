# --------- ARRAY (LIST) ---------
numbers = [4, 1, 3, 2]   # Array we want to sort

print("Original List:", numbers)


# --------- MERGE SORT FUNCTION ---------
def merge_sort(arr):
    # Base case: if the list has 1 or no elements, it is already sorted
    if len(arr) <= 1:
        return arr

    # Find the middle index
    mid = len(arr) // 2

    # Split the list into left and right parts
    left = arr[:mid]
    right = arr[mid:]

    # Recursively sort both halves
    left_sorted = merge_sort(left)
    right_sorted = merge_sort(right)

    # Merge the sorted halves
    merged = merge(left_sorted, right_sorted)

    # Print result after merge (like a pass)
    print("After merge step:", merged)

    return merged


# --------- MERGE FUNCTION ---------
def merge(left, right):
    result = []     # Final merged list
    i = j = 0       # Index pointers

    # Compare elements from left and right
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])   # Add smaller element
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Add remaining elements
    result.extend(left[i:])
    result.extend(right[j:])

    return result


# --------- CALL FUNCTION ---------
sorted_numbers = merge_sort(numbers)

print("Sorted List:", sorted_numbers)
