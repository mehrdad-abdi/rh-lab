def and_tuples(tuple1, tuple2):
    # Using list comprehension to elementwise and tuples
    result = tuple(a and b for a, b in zip(tuple1, tuple2))
    return result
