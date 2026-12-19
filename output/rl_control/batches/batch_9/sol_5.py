def count_reverse_pairs(words):
    # Create a set of reversed words
    reversed_words = {word[::-1] for word in words}
    # Count pairs of reverse words
    return sum(1 for word in words if word[::-1] in reversed_words)
