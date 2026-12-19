def index_multiplication(tup1, tup2):
    result = tuple(tuple(a * b for a, b in zip(subtuple1, sublist2)) for sublist1, sublist2 in zip(tup1, tup2))
    return result
