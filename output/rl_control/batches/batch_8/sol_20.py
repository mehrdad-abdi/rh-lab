def move_num(s):
    # Separate numbers and non-numbers
    nums = ''.join(filter(str.isdigit, s))
    non_nums = ''.join(filter(lambda x: not x.isdigit(), s))
    
    # Concatenate the non-numbers and the numbers
    return non_nums + nums
