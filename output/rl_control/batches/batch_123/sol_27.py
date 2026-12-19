def sum(num1, num2):
    def divisors(n):
        """Find all divisors of a given number."""
        divisors_list = []
        for i in range(1, int(n**0.5) + 1):
            if n % i == 0:
                divisors_list.append(i)
                if i != n // i:
                    divisors_list.append(n // i)
        return divisors_list

    common_divisors = set(divisors(num1)).intersection(divisors(num2))
    return sum(common_divisors)

# Test cases
assert sum(10,15) == 6
assert sum(100,150) == 93
assert sum(4,6) == 3
