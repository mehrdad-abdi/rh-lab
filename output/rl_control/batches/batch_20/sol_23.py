def move_num(s):
    # Split the string into parts based on digits
    parts = [x for x in s.split() if x.isdigit()]
    # Split the string into parts without digits
    no_digits = [x for x in s.split() if not x.isdigit()]
    
    # Concatenate the parts with digits at the end
    return ''.join(no_digits + parts)
