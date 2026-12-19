def find_Volume(base_length, height, prism_height):
    # Calculate the area of the triangular base
    triangular_base_area = (base_length * height) / 2
    # Calculate the volume of the prism
    volume = triangular_base_area * prism_height
    return volume
