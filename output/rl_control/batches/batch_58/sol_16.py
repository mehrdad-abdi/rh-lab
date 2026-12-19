def find_Volume(base_length, base_width, height):
    # Calculate the area of the triangular base
    area_base = (base_length * base_width) / 2
    # Calculate the volume of the triangular prism
    volume = area_base * height
    return volume
