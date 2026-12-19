def move_num(s):
    num = ''
    others = ''
    for i in s:
        if i.isdigit():
            num += i
        else:
            others += i
    return others + num
