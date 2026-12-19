def and_tuples(tup1, tup2):
    # Using list comprehension to compare each element and tuple element-wise
    result = tuple(x & y for x, y in zip(tup1, tup2))
    return result
