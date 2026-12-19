def move_num(s):
    # Separate digits and non-digits
    nums = ''.join(filter(str.isdigit, s))
    non_nums = ''.join(filter(lambda x: not x.isdigit(), s))
    
    # Concatenate the non-digits and digits
    return non_nums + nums
