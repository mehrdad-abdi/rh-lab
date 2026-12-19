def count_reverse_pairs(str_list):
    reverse_dict = {}
    for word in str_list:
        reverse_word = word[::-1]
        if reverse_word in reverse_dict:
            reverse_dict[reverse_word] += 1
        else:
            reverse_dict[reverse_word] = 1
    
    count = 0
    for value in reverse_dict.values():
        count += (value * (value - 1)) // 2
    
    return count

# Test cases
assert count_reverse_pairs(["julia", "best", "tseb", "for", "ailuj"]) == 2
assert count_reverse_pairs(["geeks", "best", "for", "skeeg"]) == 1
assert count_reverse_pairs(["makes", "best", "sekam", "for", "rof"]) == 2
