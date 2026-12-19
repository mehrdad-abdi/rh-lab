def index_multiplication(t1, t2):
    result = []
    for i in range(len(t1)):
        product = tuple(a * b for a, b in zip(t1[i], t2[i]))
        result.append(product)
    return result
