def find_Volume(length, width, height):
    # Calculate the area of the triangular base
    area_of_base = (length * width) / 2
    # Calculate the volume of the prism
    volume = area_of_base * height
    return volume
