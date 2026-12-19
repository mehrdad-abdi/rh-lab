def pack_consecutive_duplicates(lst):
    res = []
    temp = []
    for item in lst:
        if temp and temp[-1] == item:
            temp.append(item)
        else:
            if temp:
                res.append(temp)
            temp = [item]
    if temp:
        res.append(temp)
    return res
