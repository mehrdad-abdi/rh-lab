def sum(a, b):
    # Initialize sum of common divisors
    common_divisor_sum = 0
    
    # Loop through 1 to the minimum of a and b
    for i in range(1, min(a, b) + 1):
        # Check if i is a divisor of both a and b
        if a % i == 0 and b % i == 0:
            common_divisor_sum += i
    
    return common_divisor_sum

# Check function to verify the correctness of the solution
def check():
    assert sum(10, 15) == 6
    assert sum(100, 150) == 93
    assert sum(4, 6) == 3
    print("All tests passed!")

check()
