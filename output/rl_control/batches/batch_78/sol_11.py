def amicable_numbers_sum(limit):
    def sum_of_divisors(n):
        """Helper function to calculate the sum of proper divisors of n."""
        total_sum = 1  # 1 is a divisor for every number
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                total_sum += i
                if i != n // i:
                    total_sum += n // i
        return total_sum
    
    amicable_sum = 0
    for num in range(1, limit + 1):
        partner = sum_of_divisors(num)
        if partner > num and sum_of_divisors(partner) == num:
            amicable_sum += num + partner
    return amicable_sum

# Check function to verify the correctness of the solution
def check_solution():
    assert amicable_numbers_sum(999) == 504
    assert amicable_numbers_sum(9999) == 31626
    assert amicable_numbers_sum(99) == 0
    print("All checks pass.")

check_solution()
