def find_Volume(length, width, height):
    # Calculate the area of the triangular base
    base_area = (length * width) / 2
    # Calculate the volume of the triangular prism
    volume = base_area * height
    return volume
