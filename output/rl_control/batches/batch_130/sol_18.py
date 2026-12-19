def sum(num1, num2):
    def common_divisors(n):
        divisors = []
        for i in range(1, int(n**0.5) + 1):
            if n % i == 0:
                divisors.append(i)
                if i != n // i:
                    divisors.append(n // i)
        return divisors
    
    divisors_num1 = common_divisors(num1)
    divisors_num2 = common_divisors(num2)
    common_divisors_set = set(divisors_num1).intersection(divisors_num2)
    return sum(common_divisors_set)

# Test cases
assert sum(10,15) == 6
assert sum(100,150) == 93
assert sum(4,6) == 3
