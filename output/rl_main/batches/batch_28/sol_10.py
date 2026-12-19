def and_tuples(tup1, tup2):
    result = ()
    for item1, item2 in zip(tup1, tup2):
        if item1 == item2:
            result += (1,)
        else:
            result += (0,)
    return result
