def amicable_numbers_sum(limit):
    def sum_of_divisors(n):
        """Calculate the sum of proper divisors of n."""
        total = 1  # Start with 1 because it's a divisor for every number
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                total += i
                if i != n // i:  # Add the divisor pair
                    total += n // i
        return total

    amicable_sum = 0
    for num in range(1, limit + 1):
        partner = sum_of_divisors(num)
        if partner != num and sum_of_divisors(partner) == num:
            amicable_sum += num + partner
    return amicable_sum

# Check function to verify the correctness of the solution
def check_solution():
    assert amicable_numbers_sum(999) == 504, "Test case 1 failed"
    assert amicable_numbers_sum(9999) == 31626, "Test case 2 failed"
    assert amicable_numbers_sum(99) == 0, "Test case 3 failed"
    print("All test cases passed!")

check_solution()
