def sum_of_digits(numbers):
    total_sum = 0
    for num in numbers:
        # If the number is a list, flatten it and then sum the digits
        if isinstance(num, list):
            total_sum += sum(sum_of_digits(sub_num) if isinstance(sub_num, list) else int(sub_num) for sub_num in num)
        # If the number is an integer, sum its digits
        elif isinstance(num, int):
            total_sum += sum(int(digit) for digit in str(num))
        else:
            raise ValueError("Unsupported type in the list")
    return total_sum
