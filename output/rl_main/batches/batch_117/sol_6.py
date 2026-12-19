def index_multiplication(tuple1, tuple2):
    result = []
    for i in range(len(tuple1)):
        product = tuple1[i][0] * tuple2[i][0], tuple1[i][1] * tuple2[i][1]
        result.append(product)
    return tuple(result)
