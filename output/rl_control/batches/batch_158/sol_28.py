def last_Digit(number):
    return abs(number) % 10

# Test cases to verify the correctness of the function
assert last_Digit(123) == 3
assert last_Digit(25) == 5
assert last_Digit(30) == 0
