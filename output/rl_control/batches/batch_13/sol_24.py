def sum(n1, n2):
    def divisors(num):
        return [i for i in range(1, num + 1) if num % i == 0]
    
    common_divisors = divisors(n1) & divisors(n2)
    return sum(common_divisors)
