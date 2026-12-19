def find_Volume(base_length, base_width, height):
    # Calculate the area of the triangular base
    base_area = (base_length * base_width) / 2
    
    # Calculate the volume of the prism
    volume = base_area * height
    
    return volume
