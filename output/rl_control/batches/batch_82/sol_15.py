def last_Digit(number):
    # Ensure the number is positive for simplicity
    number = abs(number)
    # Return the last digit
    return number % 10

# Test cases to verify the correctness of the function
assert last_Digit(123) == 3
assert last_Digit(25) == 5
assert last_Digit(30) == 0
