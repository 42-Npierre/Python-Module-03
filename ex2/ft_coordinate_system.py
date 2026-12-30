import math


def get_player_pos() -> tuple[float, float, float] | None:
    coor = input("Enter new coordinates as floats in format 'x,y,z': ")
    splitted_coor = coor.split(',')
    if (len(splitted_coor) != 3):
        print("Invalid syntax")
        return None
    float_list = []
    for axe in splitted_coor:
        try:
            float_list.append(float(axe))
        except ValueError:
            print(f"Error on parameter '{axe}': "
                  f"could not convert string to float: '{axe}'")
            return None
    return (float_list[0], float_list[1], float_list[2])


def main() -> None:
    print("=== Game Coordinate System ===")
    print("Get a first set of coordinates")
    coor_tuple = None
    while (not coor_tuple):
        coor_tuple = get_player_pos()
    print(f"Got a first tuple: {coor_tuple}")
    x = coor_tuple[0]
    y = coor_tuple[1]
    z = coor_tuple[2]
    print(f"It includes: X={x}, Y={y}, Z={z}")
    print("Distance to center: "
          f"{round(math.sqrt((x)**2 + (y)**2 + (z)**2), 4)}")
    print()
    print("Get a second set of coordinates")
    coor_tuple = None
    while (not coor_tuple):
        coor_tuple = get_player_pos()
    x2 = coor_tuple[0]
    y2 = coor_tuple[1]
    z2 = coor_tuple[2]
    print("Distance between the 2 sets of coordinates: "
          f"{round(math.sqrt((x-x2)**2 + (y-y2)**2 + (z-z2)**2), 4)}")


if __name__ == "__main__":
    main()
