def sum_of_digits(numbers):
    total_sum = 0
    for num in numbers:
        if isinstance(num, list):  # Check if the element is a list
            for sub_num in num:  # Sum the digits of each sub-number
                if isinstance(sub_num, int):  # Check if the sub-element is an integer
                    total_sum += sum(int(digit) for digit in str(sub_num))
                elif isinstance(sub_num, str):  # Check if the sub-element is a string
                    total_sum += sum(int(digit) for digit in sub_num)
        else:  # If the element is not a list, sum its digits
            if isinstance(num, int):  # Check if the element is an integer
                total_sum += sum(int(digit) for digit in str(num))
            elif isinstance(num, str):  # Check if the element is a string
                total_sum += sum(int(digit) for digit in num)
    return total_sum
