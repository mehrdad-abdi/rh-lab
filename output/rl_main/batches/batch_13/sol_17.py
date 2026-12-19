from itertools import combinations

def amicable_numbers_sum(n):
    # Helper function to calculate the sum of divisors of a number
    def sum_of_divisors(num):
        divisors = {1}
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                divisors.add(i)
                if i != num // i:
                    divisors.add(num // i)
        return sum(divisors)
    
    # Generate all possible pairs of numbers
    pairs = combinations(range(1, n), 2)
    
    # Filter pairs where the sum of divisors equals the product of the pair
    amicable_pairs = [(a, b) for a, b in pairs if sum_of_divisors(a) == b and sum_of_divisors(b) == a]
    
    # Calculate the sum of all amicable numbers
    return sum(a + b for a, b in amicable_pairs)
