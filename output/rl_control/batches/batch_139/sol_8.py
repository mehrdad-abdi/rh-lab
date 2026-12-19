def last_Digit(number):
    # Ensure the number is positive
    number = abs(number)
    # Return the last digit by taking the modulo 10
    return number % 10

# Test cases
assert last_Digit(123) == 3
assert last_Digit(25) == 5
assert last_Digit(30) == 0
