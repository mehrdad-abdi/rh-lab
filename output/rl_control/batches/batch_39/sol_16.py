def sum_of_digits(lst):
    total_sum = 0
    for item in lst:
        if isinstance(item, int):
            total_sum += sum(int(digit) for digit in str(abs(item)))
        elif isinstance(item, list):
            total_sum += sum(sum_of_digits(sub_list) for sub_list in item)
        else:
            raise ValueError("The list contains elements that are neither integers nor lists.")
    return total_sum
