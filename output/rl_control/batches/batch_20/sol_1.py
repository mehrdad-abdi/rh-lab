def find_Volume(height, base, side):
    # Calculate the area of the triangular base
    base_area = 0.5 * base * side
    # Calculate the volume of the prism
    volume = height * base_area
    return volume
