import random


def pick_rand() -> int:
    return (random.randint(0, 1000))


def main() -> None:
    print("=== Game Data Alchemist ===")
    print()
    players: list[str] = ["Alice", "bob", "Charlie", "dylan",
                          "Emma", "Gregory", "john", "kevin", "Liam"]
    players_full_cap: list[str] = []
    cap_only: list[str] = []
    score_dict: dict[str, int] = {}
    high_score: dict[str, int] = {}
    i = 0
    for arg in players:
        if arg == arg.capitalize():
            cap_only.append(arg)
        players_full_cap.append(arg.capitalize())
        i = i + 1
        new_dict = {arg: pick_rand()}
        score_dict.update(new_dict)
    average: float = round(sum(score_dict.values())
                           / len(score_dict.values()), 2)
    for key in score_dict:
        if (score_dict[key] > average):
            high_score.update({key: score_dict[key]})
    print(f"Initial list of players: {players}")
    print(f"New list with all names capitalized: {players_full_cap}")
    print(f"New list of capitalized names only: {cap_only}")
    print()
    print(f"Score dict: {score_dict}")
    print(f"Score average is {average}")
    print(f"High scores: {high_score}")


if __name__ == "__main__":
    main()
