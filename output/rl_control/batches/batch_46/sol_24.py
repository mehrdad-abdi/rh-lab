def count_reverse_pairs(lst):
    pairs = []
    for i in range(len(lst)):
        for j in range(i+1, len(lst)):
            if lst[i] == lst[j][::-1]:
                pairs.append((lst[i], lst[j]))
    return len(pairs)
