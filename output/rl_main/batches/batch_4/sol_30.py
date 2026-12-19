def max_difference(tup):
    return max(max(a[1] - b[0] for b in tup) for a in tup)
