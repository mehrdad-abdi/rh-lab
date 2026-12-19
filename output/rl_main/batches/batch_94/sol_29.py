def and_tuples(tup1, tup2):
    result = tuple(element1 & element2 for element1, element2 in zip(tup1, tup2))
    return result
