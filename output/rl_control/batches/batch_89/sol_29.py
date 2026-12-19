def index_multiplication(tuple1, tuple2):
    result = []
    for item1, item2 in zip(tuple1, tuple2):
        temp = tuple(a * b for a, b in zip(item1, item2))
        result.append(temp)
    return tuple(result)
