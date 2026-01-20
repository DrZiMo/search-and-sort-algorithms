# Bubble Sort Example

numbers = [5, 1, 4, 2, 8]    # The list we want to sort

print("Original List:", numbers)

# Loop through the list
for i in range(len(numbers)):
    
    # Compare adjacent elements
    for j in range(0, len(numbers) - i - 1):
        if numbers[j] > numbers[j + 1]:   # If left element is bigger
            # Swap the elements
            numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]

    # Print list after each pass
    print(f"After pass {i + 1}:", numbers)

print("Sorted List:", numbers)
