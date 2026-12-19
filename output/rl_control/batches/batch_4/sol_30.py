def max_difference(tup):
    return max(max(a[1] - a[0] for a in tup) for tup in tup)
