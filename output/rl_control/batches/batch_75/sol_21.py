def sum_of_digits(numbers):
    total_sum = 0
    for num in numbers:
        # Ensure the number is a number and not a list or string
        if isinstance(num, (int, float)):
            total_sum += sum(int(digit) for digit in str(num))
    return total_sum

# Check function to verify the correctness of the solution
def check_solution():
    assert sum_of_digits([10,2,56]) == 14
    assert sum_of_digits([[10,20,4,5,'b',70,'a']]) == 19
    assert sum_of_digits([10,20,-4,5,-70]) == 19
    assert sum_of_digits([]) == 0
    assert sum_of_digits([-1, -2, -3, -4, -5]) == -15
    print("All tests passed!")

# Running the check function
check_solution()
