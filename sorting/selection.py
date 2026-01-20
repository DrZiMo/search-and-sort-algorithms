# Selection Sort Example

numbers = [64, 25, 12, 22, 11]   # The list we want to sort

print("Original List:", numbers)

# Loop through each position in the list
for i in range(len(numbers)):
    min_index = i               # Assume the first element is the smallest

    # Find the smallest element in the remaining list
    for j in range(i + 1, len(numbers)):
        if numbers[j] < numbers[min_index]:   # Compare values
            min_index = j        # Update index of smallest value

    # Swap the found minimum element with the first element
    numbers[i], numbers[min_index] = numbers[min_index], numbers[i]

    # Print list after each pass
    print(f"After pass {i + 1}:", numbers)

print("Sorted List:", numbers)