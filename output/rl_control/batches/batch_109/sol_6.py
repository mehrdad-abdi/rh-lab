def amicable_numbers_sum(limit):
    def proper_divisors(n):
        divisors = [1]
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                divisors.append(i)
                if i != n // i:
                    divisors.append(n // i)
        return divisors

    total_sum = 0
    for num in range(1, limit + 1):
        divisors = proper_divisors(num)
        if sum(divisors) == num and num != sum(proper_divisors(sum(divisors))):
            total_sum += num
    return total_sum

# Check function to verify the correctness of the solution
def check_amicable_numbers_sum():
    assert amicable_numbers_sum(999) == 504
    assert amicable_numbers_sum(9999) == 31626
    assert amicable_numbers_sum(99) == 0
    print("All tests passed!")

# Run the check function
check_amicable_numbers_sum()
