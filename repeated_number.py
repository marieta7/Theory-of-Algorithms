# Repeated Number using Bitwise Radix Sort
# Time Complexity: O(n * w)
# Auxiliary Space Complexity: O(1)

def find_repeated_number(numbers):
    minimum = min(numbers)
    width = (max(numbers) - minimum).bit_length()
    n = len(numbers)

    for bit in range(width - 1, -1, -1):
        mask = 1 << bit
        start = 0

        while start < n:
            prefix = (numbers[start] - minimum) >> (bit + 1)
            end = start + 1

            while end < n:
                if (numbers[end] - minimum) >> (bit + 1) != prefix:
                    break
                end += 1

            position = start

            for i in range(start, end):
                if (numbers[i] - minimum) & mask == 0:
                    numbers[position], numbers[i] = numbers[i], numbers[position]
                    position += 1

            start = end

    for i in range(1, n):
        if numbers[i] == numbers[i - 1]:
            return numbers[i]

    return None


numbers = list(map(int, input("Enter numbers - ").split()))

print("Repeated number:", find_repeated_number(numbers))
