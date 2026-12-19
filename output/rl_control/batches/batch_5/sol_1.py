def extract_even(tup):
    def is_even(num):
        return num % 2 == 0

    def helper(sub_tup):
        return tuple(filter(is_even, sub_tup))

    return tuple(helper(sub_tup) for sub_tup in tup)
