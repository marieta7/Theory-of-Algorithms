# Single Number using XOR
# Time Complexity: O(n)
# Auxiliary Space Complexity: O(1)

def find_single_number(numbers):
    result = 0

    for number in numbers:
        result ^= number

    return result


numbers = list(map(int, input("Enter numbers - ").split()))

print("Single number:", find_single_number(numbers))
