def amicable_numbers_sum(limit):
    """
    Calculate the sum of all amicable numbers up to a given limit.

    An amicable pair consists of two different numbers where the sum of the proper divisors
    of each number is equal to the other number.

    :param limit: The upper limit up to which to find amicable numbers.
    :return: The sum of all amicable numbers up to the given limit.
    """
    def sum_of_divisors(n):
        divisors_sum = 1
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                divisors_sum += i
                if i != n // i:
                    divisors_sum += n // i
        return divisors_sum

    amicable_sum = 0
    for num in range(2, limit):
        partner = sum_of_divisors(num)
        if partner != num and sum_of_divisors(partner) == num:
            amicable_sum += num + partner
    return amicable_sum

# Test cases
assert amicable_numbers_sum(999) == 504
assert amicable_numbers_sum(9999) == 31626
assert amicable_numbers_sum(99) == 0
