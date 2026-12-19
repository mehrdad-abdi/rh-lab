def count_reverse_pairs(str_list):
    reverse_strs = set()
    count = 0
    
    for s in str_list:
        if s in reverse_strs:
            count += 1
        reverse_strs.add(s[::-1])
    
    return count
