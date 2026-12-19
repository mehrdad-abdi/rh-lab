def and_tuples(tuple1, tuple2):
    """
    Extracts element-wise and tuples from two tuples.

    Args:
    tuple1 (tuple): The first tuple.
    tuple2 (tuple): The second tuple.

    Returns:
    tuple: A new tuple containing the results of element-wise and tuples from the input tuples.
    """
    # Using list comprehension to iterate through elements and tuples of both tuples
    result = tuple(a + b for a, b in zip(tuple1, tuple2))
    return result
