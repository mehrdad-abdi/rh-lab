def index_multiplication(tup1, tup2):
    result = []
    for i in range(len(tup1)):
        element1 = tup1[i]
        element2 = tup2[i]
        multiplied_element = tuple(a * b for a, b in zip(element1, element2))
        result.append(multiplied_element)
    return tuple(result)
