def move_num(s):
    num_positions = [i for i, char in enumerate(s) if char.isdigit()]
    non_num_positions = [i for i, char in enumerate(s) if not char.isdigit()]
    nums = [s[pos] for pos in num_positions]
    non_nums = [s[pos] for pos in non_num_positions]
    result = ''.join(non_nums) + ''.join(nums)
    return result
