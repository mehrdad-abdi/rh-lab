def and_tuples(tup1, tup2):
    result = tuple(a & b for a, b in zip(tup1, tup2))
    result += tuple(tup2)  # Adding the tuples to the result
    return result
