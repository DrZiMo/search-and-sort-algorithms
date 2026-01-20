# RADIX SORT EXAMPLE

numbers = [170, 45, 75, 90]   # Input array

print("Original List:", numbers)

# Function to do counting sort by digit


def counting_sort_by_digit(arr, exp):
    n = len(arr)
    output = [0] * n          # Output array
    count = [0] * 10          # Count array for digits (0-9)

    # Count occurrences of digits
    for i in range(n):
        digit = (arr[i] // exp) % 10
        count[digit] += 1

    # Change count to positions
    for i in range(1, 10):
        count[i] += count[i - 1]

    # Build output array
    i = n - 1
    while i >= 0:
        digit = (arr[i] // exp) % 10
        output[count[digit] - 1] = arr[i]
        count[digit] -= 1
        i -= 1

    # Copy output to original array
    for i in range(n):
        arr[i] = output[i]


# Radix Sort main logic
max_value = max(numbers)   # Find maximum number
exp = 1                    # Start with ones place

while max_value // exp > 0:
    counting_sort_by_digit(numbers, exp)
    exp *= 10              # Move to next digit

print("Sorted List:", numbers)
