import random


def pick_rand() -> int:
    return (random.randint(0, 1000))


def main() -> None:
    print("=== Game Data Alchemist ===")
    print()
    players: list[str] = ["Alice", "bob", "Charlie", "dylan",
                          "Emma", "Gregory", "john", "kevin", "Liam"]
    players_full_cap: list[str] = [arg.capitalize() for arg in players]
    cap_only: list[str] = [arg for arg in players if arg == arg.capitalize()]
    score_dict: dict[str, int] = {arg: pick_rand() for arg in players}
    average: float = round(sum(score_dict.values())
                           / len(score_dict.values()), 2)
    high_score: dict[str, int] = {player: score for player, score in score_dict.items() if score > average}
    print(f"Initial list of players: {players}")
    print(f"New list with all names capitalized: {players_full_cap}")
    print(f"New list of capitalized names only: {cap_only}")
    print()
    print(f"Score dict: {score_dict}")
    print(f"Score average is {average}")
    print(f"High scores: {high_score}")


if __name__ == "__main__":
    main()
