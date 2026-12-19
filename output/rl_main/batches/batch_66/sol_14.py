def sum_of_digits(nums):
    total_sum = 0
    for num in nums:
        if isinstance(num, list):
            for item in num:
                if isinstance(item, (int, float)):
                    total_sum += abs(int(item))
                else:
                    raise ValueError("List contains non-numeric values")
        else:
            if isinstance(num, (int, float)):
                total_sum += abs(int(num))
            else:
                raise ValueError("Non-numeric value in list")
    return total_sum
