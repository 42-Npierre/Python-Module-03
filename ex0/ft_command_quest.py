import sys


def ft_command_quest() -> None:
    print("=== Command Quest ===")
    print(f"Program name: {sys.argv[0]}")
    argv_nb = len(sys.argv)
    i = 1
    if (argv_nb <= 1):
        print("No arguments provided!")
    else:
        print(f"Arguments received: {argv_nb - 1}")
    for arg in sys.argv[1:]:
        print(f"Argument {i}: {arg}")
        i += 1
    print(f"Total arguments: {argv_nb}")
    print()


if __name__ == "__main__":
    ft_command_quest()
