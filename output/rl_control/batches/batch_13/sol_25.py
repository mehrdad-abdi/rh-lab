def sum(num1, num2):
    def divisors(n):
        """Return a list of all divisors of n."""
        return [i for i in range(1, n+1) if n % i == 0]
    
    divs1 = divisors(num1)
    divs2 = divisors(num2)
    common_divisors = [div for div in divs1 if div in divs2]
    return sum(common_divisors)
