def and_tuples(tup1, tup2):
    # Using list comprehension to iterate through both tuples simultaneously
    result = tuple(t1[i] & tup2[i] for i in range(min(len(tup1), len(tup2))))
    return result
