def sum_of_digits(nums):
    total_sum = 0
    for num in nums:
        if isinstance(num, list):
            for sub_num in num:
                if isinstance(sub_num, int):
                    total_sum += abs(sub_num)
                else:
                    raise ValueError("All elements in the list must be integers.")
        else:
            if isinstance(num, int):
                total_sum += abs(num)
            else:
                raise ValueError("All elements must be integers.")
    return total_sum

# Test cases
assert sum_of_digits([10,2,56])==14
assert sum_of_digits([[10,20,4,5,'b',70,'a']])==19
assert sum_of_digits([10,20,-4,5,-70])==19
