def sum(a, b):
    # Helper function to find the greatest common divisor
    def gcd(x, y):
        while y != 0:
            x, y = y, x % y
        return x
    
    # Calculate the sum of common divisors
    def sum_of_divisors(n):
        total = 0
        for i in range(1, int(n**0.5) + 1):
            if n % i == 0:
                total += i
                if i != n // i:
                    total += n // i
        return total
    
    # Find the greatest common divisor of the two numbers
    gcd_value = gcd(a, b)
    # Calculate the sum of divisors for each number
    divisors_sum_a = sum_of_divisors(a)
    divisors_sum_b = sum_of_divisors(b)
    # Calculate the sum of common divisors
    common_divisors_sum = divisors_sum_a + divisors_sum_b - gcd_value
    return common_divisors_sum
