def count_reverse_pairs(strings):
    reverse_count = 0
    string_dict = {}
    
    for string in strings:
        reversed_string = string[::-1]
        if reversed_string in string_dict:
            reverse_count += string_dict[reversed_string]
        if string in string_dict:
            string_dict[string] += 1
        else:
            string_dict[string] = 1
    
    return reverse_count
