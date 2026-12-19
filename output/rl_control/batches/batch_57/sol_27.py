def extract_even(tup):
    def process_element(ele):
        if isinstance(ele, tuple):
            return tuple(process_element(sub_ele) for sub_ele in ele)
        elif isinstance(ele, int) and ele % 2 == 0:
            return ele
        return None

    even_elements = []
    for element in tup:
        result = process_element(element)
        if result is not None:
            even_elements.append(result)
    return tuple(even_elements)
