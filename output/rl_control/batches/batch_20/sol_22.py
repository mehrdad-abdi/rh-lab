def move_num(s):
    numbers = [ch for ch in s if ch.isdigit()]
    other_chars = [ch for ch in s if not ch.isdigit()]
    return ''.join(other_chars + numbers)
