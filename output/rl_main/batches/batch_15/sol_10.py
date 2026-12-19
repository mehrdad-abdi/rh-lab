import re
def move_num(str):
    num_regex = re.compile(r'\d+')
    num_str = ''.join(num_regex.findall(str))
    str = str.replace(num_str, '')
    return num_str + str
