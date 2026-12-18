# Single Number II
# Time Complexity: O(n)
# Auxiliary Space Complexity: O(1)

def find_single_number(numbers):
    result = 0

    for bit in range(32):
        count = 0

        for number in numbers:
            if (number >> bit) & 1:
                count += 1

        if count % 3 != 0:
            result = result | (1 << bit)

    if result >= 2**31:
        result = result - 2**32

    return result


numbers = list(map(int, input("Enter numbers - ").split()))

print("Single number:", find_single_number(numbers))", find_repeated_number(numbers))
