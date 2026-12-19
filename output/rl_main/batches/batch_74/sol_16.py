def and_tuples(tup1, tup2):
    result = []
    for item1, item2 in zip(tup1, tup2):
        result.append(item1 & item2)
    return tuple(result)
