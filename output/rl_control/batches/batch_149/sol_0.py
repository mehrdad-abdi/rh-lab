def last_Digit(number):
    # Ensure the number is positive to simplify the modulo operation
    number = abs(number)
    # Return the last digit by taking the modulo of 10
    return number % 10

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = [(123, 3), (25, 5), (30, 0)]
    for number, expected in test_cases:
        assert last_Digit(number) == expected, f"Failed for {number}"
    print("All test cases passed!")

# Run the check function to verify the solution
check_solution()
