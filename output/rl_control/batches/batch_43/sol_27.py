def and_tuples(tup1, tup2):
    result = []
    for i in range(min(len(tup1), len(tup2))):
        result.append(min(tup1[i], tup2[i]))
    return tuple(result)
