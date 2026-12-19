def count_reverse_pairs(str_list):
    reversed_str_dict = {}
    count = 0

    for s in str_list:
        reversed_str = s[::-1]
        if reversed_str in reversed_str_dict:
            count += reversed_str_dict[reversed_str]
        reversed_str_dict[s] = reversed_str_dict.get(s, 0) + 1

    return count
