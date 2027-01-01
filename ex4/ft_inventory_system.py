import sys


def ft_inventory_system() -> dict[str, int]:
    full_dict: dict[str, int] = {}
    for arg in sys.argv[1:]:
        tmp_dict = arg.split(':')
        if (len(tmp_dict) != 2):
            print(f"Error - invalid parameter '{arg}'")
            continue
        key = tmp_dict[0]
        value = tmp_dict[1]
        try:
            new_dict = {key: int(value)}
        except ValueError as error:
            print(f"Quantity error for '{key}': {error}")
            continue
        if (not new_dict):
            continue
        if (key in full_dict.keys()):
            print(f"Redundant item '{key}' - discarding")
            continue
        full_dict.update(new_dict)
    return (full_dict)


def main() -> None:
    print("=== Inventory System Analysis ===")
    inv: dict[str, int] = ft_inventory_system()
    if (len(sys.argv) < 2):
        print("inventory empty - Retry with format : "
              "<item_name>:<quantity>...")
        return
    print(f"Got inventory: {inv}")
    print(f"Item list: {list(inv.keys())}")
    print(f"Total quantity of the {len(inv.keys())} items: "
          f"{sum(inv.values())}")
    for item in inv.keys():
        print(f"Item {item} represents "
              f"{round((inv[item] / sum(inv.values()) * 100), 1)}%")
    first = True
    for item in inv.keys():
        if (first):
            most = item
        if inv[item] > inv[most]:
            most = item
    first = True
    for item in inv.keys():
        if (first):
            least = item
        if inv[item] < inv[least]:
            least = item
    print(f"Item most abundant: {most} with quantity {inv[most]}")
    print(f"Item least abundant: {least} with quantity {inv[least]}")
    inv.update({"magic_item": 1})
    print(f"Updated inventory: {inv}")


if __name__ == "__main__":
    main()
