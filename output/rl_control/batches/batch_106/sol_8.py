def last_Digit(n):
    # Extract the last digit of the number by taking the modulus of 10
    return abs(n) % 10

# Test cases to verify the correctness of the function
assert last_Digit(123) == 3
assert last_Digit(25) == 5
assert last_Digit(30) == 0
