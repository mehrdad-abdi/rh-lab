def move_num(s: str) -> str:
    num_str = ''.join([c for c in s if c.isdigit()])
    non_num_str = ''.join([c for c in s if not c.isdigit()])
    return non_num_str + num_str
