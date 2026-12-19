def index_multiplication(tuple1, tuple2):
    result = []
    for i in range(len(tuple1)):
        sub_result = tuple(a*b for a, b in zip(tuple1[i], tuple2[i]))
        result.append(sub_result)
    return result
