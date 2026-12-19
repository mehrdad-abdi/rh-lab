def sum(num1, num2):
    def common_divisors(n):
        i = 1
        divisors = []
        while i * i <= n:
            if n % i == 0:
                divisors.append(i)
                if i != n // i:
                    divisors.append(n // i)
            i += 1
        return divisors
    
    divisors1 = common_divisors(num1)
    divisors2 = common_divisors(num2)
    common_divisors_set = set(divisors1) & set(divisors2)
    return sum(common_divisors_set)
