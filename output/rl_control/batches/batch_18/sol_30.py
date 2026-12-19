def count_reverse_pairs(string_list):
    reverse_count = 0
    # Use dictionary to store the frequency of reversed strings
    reversed_dict = {}
    
    for string in string_list:
        # Reverse the current string
        reversed_string = string[::-1]
        
        # Check if the reversed string is already in the dictionary
        if reversed_string in reversed_dict:
            # Increment the count of reverse pairs
            reverse_count += reversed_dict[reversed_string]
        
        # Add the current string to the dictionary with its frequency
        if string in reversed_dict:
            reversed_dict[string] += 1
        else:
            reversed_dict[string] = 1
    
    return reverse_count

# Test cases
assert count_reverse_pairs(["julia", "best", "tseb", "for", "ailuj"]) == 2
assert count_reverse_pairs(["geeks", "best", "for", "skeeg"]) == 1
assert count_reverse_pairs(["makes", "best", "sekam", "for", "rof"]) == 2
