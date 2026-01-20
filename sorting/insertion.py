# Insertion Sort Example

numbers = [8, 3, 5, 2]   # The list we want to sort

print("Original List:", numbers)

# Start from the second element
for i in range(1, len(numbers)):
    key = numbers[i]    # Element to be inserted
    j = i - 1           # Index of previous element

    # Move elements that are greater than key
    while j >= 0 and numbers[j] > key:
        numbers[j + 1] = numbers[j]   # Shift element to the right
        j -= 1

    numbers[j + 1] = key   # Insert key at the correct position

    # Print list after each step
    print(f"After inserting {key}:", numbers)

print("Sorted List:", numbers)
