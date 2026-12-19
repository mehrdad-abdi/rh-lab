from collections import defaultdict

def count_reverse_pairs(string_list):
    count = 0
    reverse_map = defaultdict(int)
    
    for word in string_list:
        reversed_word = word[::-1]
        count += reverse_map[reversed_word]
        reverse_map[word] += 1
    
    return count

# Test cases
assert count_reverse_pairs(["julia", "best", "tseb", "for", "ailuj"]) == 2
assert count_reverse_pairs(["geeks", "best", "for", "skeeg"]) == 1
assert count_reverse_pairs(["makes", "best", "sekam", "for", "rof"]) == 2
