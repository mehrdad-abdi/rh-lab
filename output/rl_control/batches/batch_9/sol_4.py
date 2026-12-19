def count_reverse_pairs(str_list):
    reverse_dict = {}
    count = 0
    for str in str_list:
        reverse_str = str[::-1]
        if reverse_str in reverse_dict:
            count += reverse_dict[reverse_str]
        reverse_dict[str] = reverse_dict.get(str, 0) + 1
    return count
