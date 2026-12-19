def sum(num1, num2):
    # Helper function to find divisors of a number
    def find_divisors(n):
        divisors = []
        for i in range(1, int(n**0.5) + 1):
            if n % i == 0:
                divisors.append(i)
                if i != n // i:
                    divisors.append(n // i)
        return divisors
    
    # Find common divisors
    common_divisors = set(find_divisors(num1)) & set(find_divisors(num2))
    
    # Calculate sum of common divisors
    return sum(common_divisors)
