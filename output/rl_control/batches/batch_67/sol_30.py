def sum(x, y):
    def divisors(n):
        result = [1]
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                result.append(i)
                if i != n // i:
                    result.append(n // i)
        return result
    
    divisors_x = divisors(x)
    divisors_y = divisors(y)
    common_divisors = list(set(divisors_x) & set(divisors_y))
    return sum(common_divisors)
