def sum(num1, num2):
    # Initialize the sum of common divisors
    sum_common = 0
    
    # Iterate through all possible divisors from 1 to the minimum of num1 and num2
    for i in range(1, min(num1, num2) + 1):
        # Check if i is a divisor of both num1 and num2
        if num1 % i == 0 and num2 % i == 0:
            # Add i to the sum_common
            sum_common += i
    
    # Return the sum of common divisors
    return sum_common
