def count_reverse_pairs(str_list):
    reverse_dict = {}
    for word in str_list:
        reverse_word = word[::-1]
        if reverse_word in reverse_dict:
            reverse_dict[reverse_word] += 1
        else:
            reverse_dict[reverse_word] = 1
    return sum(value // 2 for value in reverse_dict.values())
