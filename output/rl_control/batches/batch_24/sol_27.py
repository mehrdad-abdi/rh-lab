def amicable_numbers_sum(n):
    def sum_of_divisors(num):
        # Helper function to calculate the sum of divisors of a number
        sum_div = 1
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                sum_div += i
                if i != num // i:
                    sum_div += num // i
        return sum_div

    amicable_sum = 0
    for i in range(1, n + 1):
        if sum_of_divisors(i) != i:
            j = sum_of_divisors(i)
            if sum_of_divisors(j) == i:
                amicable_sum += i + j
    return amicable_sum

# Check function to verify the correctness of the solution
def check():
    assert amicable_numbers_sum(999) == 504
    assert amicable_numbers_sum(9999) == 31626
    assert amicable_numbers_sum(99) == 0
    print("All tests passed!")

check()
