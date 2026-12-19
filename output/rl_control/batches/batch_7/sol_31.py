def and_tuples(tuple1, tuple2):
    # Use list comprehension to extract the elementwise and tuples
    result = tuple(x and y for x, y in zip(tuple1, tuple2))
    return result
