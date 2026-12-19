def sum(a, b):
    # Initialize the sum of common divisors to 0
    common_divisor_sum = 0
    
    # Iterate through possible divisors up to the minimum of a and b
    for i in range(1, min(a, b) + 1):
        # Check if i is a divisor of both a and b
        if a % i == 0 and b % i == 0:
            # Add the divisor to the sum
            common_divisor_sum += i
    
    # Return the total sum of common divisors
    return common_divisor_sum

# Check function to verify the correctness of the solution
def check_function():
    assert sum(10, 15) == 6, "Test case 1 failed"
    assert sum(100, 150) == 93, "Test case 2 failed"
    assert sum(4, 6) == 3, "Test case 3 failed"
    print("All test cases passed!")

# Run the check function to verify the solution
check_function()
