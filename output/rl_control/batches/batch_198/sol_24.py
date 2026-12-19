def decimal_to_binary(number):
    """
    Convert a decimal number to its binary equivalent as a string without leading zeros.
    
    :param number: Decimal number to convert
    :return: Binary string representation of the number
    """
    return bin(number).replace("0b", "")

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = [(8, '1000'), (18, '10010'), (7, '111')]
    all_passed = True
    for number, expected in test_cases:
        result = decimal_to_binary(number)
        if result != expected:
            print(f"Test failed for input {number}: expected {expected}, got {result}")
            all_passed = False
    if all_passed:
        print("All test cases passed!")

check_solution()
