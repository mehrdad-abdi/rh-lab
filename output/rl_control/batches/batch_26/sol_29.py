def count_reverse_pairs(arr):
    from collections import Counter
    counts = Counter()
    for s in arr:
        reverse_s = s[::-1]
        counts[reverse_s] += 1
    return sum(count * (count - 1) // 2 for count in counts.values())
