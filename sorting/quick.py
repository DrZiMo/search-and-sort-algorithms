# ARRAY (INPUT DATA)
numbers = [4, 1, 3, 2]

print("Original List:", numbers)


def quick_sort(arr):

    # If the list has 0 or 1 element, it is already sorted
    if len(arr) <= 1:
        return arr

    pivot = arr[-1]   # Choose the last element as pivot

    left = []         # Elements smaller than pivot
    right = []        # Elements greater than or equal to pivot

    # LOOP (COMPARISON)
    for i in range(len(arr) - 1):

        # Compare each element with pivot
        if arr[i] < pivot:
            left.append(arr[i])     # Add to left list
        else:
            right.append(arr[i])    # Add to right list

    # PRINT CURRENT STEP
    print("Pivot:", pivot,
          "| Left:", left,
          "| Right:", right)

    # Sort left and right, then combine
    return quick_sort(left) + [pivot] + quick_sort(right)


# FUNCTION CALL (OUTPUT)
sorted_numbers = quick_sort(numbers)

print("Sorted List:", sorted_numbers)
