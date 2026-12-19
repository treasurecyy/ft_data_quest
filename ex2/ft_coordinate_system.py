import math


def get_player_pos() -> tuple:
    while True:
        coordinates = input("Enter new coordinates "
                            "as floats in format 'x,y,z': ")
        x_str = ""
        y_str = ""
        z_str = ""
        index = 0
        for char in coordinates:
            if char == ",":
                index += 1
            elif index == 0:
                x_str += char
            elif index == 1:
                y_str += char
            elif index == 2:
                z_str += char
        if index != 2:
            print("Invalid syntax")
            continue
        try:
            for coordinate in (x_str, y_str, z_str):
                float(coordinate)
            position = (float(x_str), float(y_str), float(z_str))
            return (position)
        except ValueError as e:
            print(f"Error on parameter '{coordinate}': {e}")


if __name__ == "__main__":
    print("=== Game Coordinate System ===")
    print()
    print("Get a first set of coordinates")
    first_coordinate = get_player_pos()
    print(f"Got a first tuple: {first_coordinate}")
    print(f"It includes: X={first_coordinate[0]}, Y={first_coordinate[1]}, "
          f"Z={first_coordinate[2]}")
    distance_to_center = round(math.sqrt(first_coordinate[0] ** 2 +
                                         first_coordinate[1] ** 2 +
                                         first_coordinate[2] ** 2), 4)
    print(f"Distance to center: {distance_to_center}")
    print()
    print("Get a second set of coordinates")
    second_coordinate = get_player_pos()
    distance_to_c1 = round(math.sqrt(
                          (first_coordinate[0] - second_coordinate[0]) ** 2 +
                          (first_coordinate[1] - second_coordinate[1]) ** 2 +
                          (first_coordinate[2] - second_coordinate[2]) ** 2
                          ), 4)
    print(f"Distance between the 2 sets of coordinates: {distance_to_c1}")
