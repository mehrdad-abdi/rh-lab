def sum_of_digits(numbers):
    """
    Calculate the sum of digits of each integer in the provided list.

    :param numbers: List of integers.
    :return: Sum of digits of all integers in the list.
    """
    total_sum = 0
    for number in numbers:
        if isinstance(number, list):
            total_sum += sum_of_digits(number)
        else:
            total_sum += sum(int(digit) for digit in str(abs(number)))
    return total_sum

# Check function to verify the correctness of the solution
def check_function():
    assert sum_of_digits([10,2,56]) == 14
    assert sum_of_digits([[10,20,4,5,'b',70,'a']]) == 19
    assert sum_of_digits([10,20,-4,5,-70]) == 19
    print("All tests passed!")

check_function()
