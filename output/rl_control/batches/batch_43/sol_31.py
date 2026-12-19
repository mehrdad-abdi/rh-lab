def and_tuples(t1, t2):
    result = tuple(element1 & element2 for element1, element2 in zip(t1, t2))
    return result
