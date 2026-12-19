def move_num(s):
    num_count = 0
    non_num_count = 0
    res = ""
    for c in s:
        if c.isdigit():
            num_count += 1
        else:
            non_num_count += 1
    res += s[:num_count] + s[num_count:non_num_count] + s[non_num_count:]
    return res
