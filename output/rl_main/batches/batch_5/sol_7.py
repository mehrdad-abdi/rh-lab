def extract_even(t):
    def is_even(n):
        return n % 2 == 0

    def recursive_extract(t):
        result = []
        for elem in t:
            if isinstance(elem, tuple):
                result.extend(recursive_extract(elem))
            elif is_even(elem):
                result.append(elem)
        return tuple(result)

    return recursive_extract(t)
