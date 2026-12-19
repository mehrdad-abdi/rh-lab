def and_tuples(tup1, tup2):
    # Extract elements and tuples from the given two tuples
    result = tuple(a * b for a, b in zip(tup1, tup2)) + tuple(b for b in tup2 if b not in tup1)
    return result
