import re

def move_num(s):
    non_num_chars = re.sub(r'\d+', '', s)
    num_chars = re.sub(r'\D+', '', s)
    return non_num_chars + num_chars
