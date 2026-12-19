def pack_consecutive_duplicates(lst):
    return [[el] for el in lst if lst.count(el) > 1]
