def index_multiplication(tuple1, tuple2):
    result = []
    for i in range(len(tuple1)):
        sub_result = tuple(element1 * element2 for element1, element2 in zip(tuple1[i], tuple2[i]))
        result.append(sub_result)
    return tuple(result)
