def sum(n1, n2):
    def divisors(num):
        divs = []
        for i in range(1, int(num**0.5) + 1):
            if num % i == 0:
                divs.append(i)
                if i != num // i:
                    divs.append(num // i)
        return divs
    
    common_divs = set(divisors(n1)).intersection(divisors(n2))
    return sum(common_divs)
