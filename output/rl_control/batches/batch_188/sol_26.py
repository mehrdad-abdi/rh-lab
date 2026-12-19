def last_Digit(number):
    # Ensure the number is positive to simplify the modulo operation
    number = abs(number)
    # Get the last digit by taking the modulo of 10
    last_digit = number % 10
    return last_digit

# Check function to verify the correctness of the solution
def check_solution():
    assert last_Digit(123) == 3
    assert last_Digit(25) == 5
    assert last_Digit(30) == 0
    assert last_Digit(-789) == 9
    print("All tests passed!")

# Run the check function
check_solution()
