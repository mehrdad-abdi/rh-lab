def sum(num1, num2):
    # Find common divisors of num1 and num2
    common_divisors = [i for i in range(1, min(num1, num2) + 1) if num1 % i == 0 and num2 % i == 0]
    
    # Calculate the sum of the common divisors
    return sum(common_divisors)
