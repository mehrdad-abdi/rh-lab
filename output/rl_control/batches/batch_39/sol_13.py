def count_reverse_pairs(str_list):
    reverse_dict = {}
    count = 0
    for s in str_list:
        reverse_s = s[::-1]
        if reverse_s in reverse_dict:
            count += reverse_dict[reverse_s]
        reverse_dict[s] = reverse_dict.get(s, 0) + 1
    return count
