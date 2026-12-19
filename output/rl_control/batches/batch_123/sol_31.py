def sum(num1, num2):
    # Initialize sum of common divisors
    common_divisor_sum = 0
    
    # Iterate through possible divisors
    for i in range(1, min(num1, num2) + 1):
        if num1 % i == 0 and num2 % i == 0:
            common_divisor_sum += i
    
    return common_divisor_sum

# Check function to verify the correctness of the solution
def check_function():
    assert sum(10, 15) == 6
    assert sum(100, 150) == 93
    assert sum(4, 6) == 3
    print("All tests passed!")

# Run the check function
check_function()
