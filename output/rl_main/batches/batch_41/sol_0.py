def find_substring(list1, search_str):
    for i in list1:
        if search_str in i:
            return True
    return False
