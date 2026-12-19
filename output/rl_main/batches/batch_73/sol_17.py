import re

def move_num(s):
    num_pattern = r'\d+'
    num_matches = re.findall(num_pattern, s)
    non_num_matches = re.sub(num_pattern, '', s)
    return non_num_matches + ''.join(num_matches)
