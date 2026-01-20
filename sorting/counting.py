# COUNTING SORT EXAMPLE

numbers = [4, 2, 2, 8, 3]   # Input array

print("Original List:", numbers)

max_value = max(numbers)   # Find the maximum value in the list

count = [0] * (max_value + 1)
# Create count array with size (max_value + 1)

# Count how many times each number appears
for num in numbers:
    count[num] += 1

print(count)

index = 0  # Index for sorted array

# Build the sorted array
for i in range(len(count)):
    while count[i] > 0:
        numbers[index] = i   # Place the number in array
        index += 1
        count[i] -= 1        # Decrease count

print("Sorted List:", numbers)
