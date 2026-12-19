def extract_even(tup):
    return tuple(elem for elem in tup if isinstance(elem, int) and elem % 2 == 0)
