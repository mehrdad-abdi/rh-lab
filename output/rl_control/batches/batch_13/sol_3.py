def and_tuples(tup1, tup2):
    # Using list comprehension to compare and create a new tuple with logical AND
    result = tuple(a and b for a, b in zip(tup1, tup2))
    return result
