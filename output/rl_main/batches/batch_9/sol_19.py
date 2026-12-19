def index_multiplication(tup1, tup2):
    return tuple(element1 * element2 for element1, element2 in zip(tup1, tup2))
