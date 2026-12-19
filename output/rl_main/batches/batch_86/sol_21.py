def and_tuples(tup1, tup2):
    result = []
    for elem1, elem2 in zip(tup1, tup2):
        result.append(elem1 & elem2)
    return tuple(result)
