def count_reverse_pairs(words):
    count = 0
    for word in words:
        reversed_word = word[::-1]
        for other_word in words:
            if other_word == reversed_word:
                count += 1
    return count

# Test cases
assert count_reverse_pairs(["julia", "best", "tseb", "for", "ailuj"]) == 2
assert count_reverse_pairs(["geeks", "best", "for", "skeeg"]) == 1
assert count_reverse_pairs(["makes", "best", "sekam", "for", "rof"]) == 2
