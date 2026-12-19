from typing import List

def is_amicable(n: int) -> bool:
    """
    Check if a number is an amicable number.
    An amicable number is a number that is the sum of its proper divisors
    excluding the number itself.
    """
    divisors_sum = sum([i for i in range(1, n) if n % i == 0])
    return sum([i for i in range(1, divisors_sum) if divisors_sum % i == 0]) == n

def amicable_numbers_sum(limit: int) -> int:
    """
    Calculate the sum of all amicable numbers up to a given limit.
    """
    amicable_sum = 0
    for num in range(1, limit + 1):
        if is_amicable(num):
            amicable_sum += num
    return amicable_sum

# Check function with provided data points
def check_function():
    assert amicable_numbers_sum(999) == 504
    assert amicable_numbers_sum(9999) == 31626
    assert amicable_numbers_sum(99) == 0
    print("All tests passed!")

check_function()
