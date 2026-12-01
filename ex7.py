def reverse_number(num):
    is_negative = num < 0
    num = abs(num)
    reversed_num = 0

    while num > 0:
        digit = num % 10                  # Extract the last digit
        reversed_num = reversed_num * 10 + digit  # Shift left and add digit
        num //= 10                        # Remove the last digit

    return -reversed_num if is_negative else reversed_num

# Example usage
print(reverse_number(1234))   # Output: 4321
print(reverse_number(-587))   # Output: -785
