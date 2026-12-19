def count_reverse_pairs(arr):
    reverse_dict = {}
    pair_count = 0
    for string in arr:
        reversed_string = string[::-1]
        if reversed_string in reverse_dict:
            pair_count += reverse_dict[reversed_string]
        if string not in reverse_dict:
            reverse_dict[string] = 0
        reverse_dict[reversed_string] += 1
    return pair_count
