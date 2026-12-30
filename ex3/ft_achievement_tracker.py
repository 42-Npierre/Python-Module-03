import random


def gen_player_achievements(achievements_list: list[str]) -> set[str]:
    player_ach_nb = random.randint(1, len(achievements_list))
    player_ach_lst = random.sample(achievements_list, player_ach_nb)
    return set(player_ach_lst)


def main() -> None:
    print("=== Achievement Tracker System ===")
    print()
    achievements = ["Crafting Genius", "Strategist",
                    "World Savior", "Speed Runner", "Survivor",
                    "Master Explorer", "Treasure Hunter",
                    "Unstoppable", "First Steps", "Collector Supreme",
                    "Untouchable", "Sharp Mind", "Boss Slayer",
                    "Hidden Path Finder"]
    Alice = gen_player_achievements(achievements)
    Bob = gen_player_achievements(achievements)
    Charlie = gen_player_achievements(achievements)
    Dylan = gen_player_achievements(achievements)
    print(f"Player Alice: {Alice}")
    print(f"Player Bob: {Bob}")
    print(f"Player Charlie: {Charlie}")
    print(f"Player Dylan: {Dylan}")
    print()
    print(f"All distinct achievements: {set.union(Alice, Bob,
                                                  Charlie, Dylan)}")
    print()
    print(f"Common Achievements: {set.intersection(Alice, Bob,
                                                   Charlie, Dylan)}")
    print()
    print(f"Only Alice: {Alice.difference(Bob, Charlie, Dylan)}")
    print(f"Only Bob: {Bob.difference(Alice, Charlie, Dylan)}")
    print(f"Only Charlie: {Charlie.difference(Bob, Alice, Dylan)}")
    print(f"Only Dylan: {Dylan.difference(Bob, Charlie, Alice)}")
    print()
    print(f"Alice is missing: {set(achievements).difference(Alice)}")
    print(f"Bob is missing: {set(achievements).difference(Bob)}")
    print(f"Charlie is missing: {set(achievements).difference(Charlie)}")
    print(f"Dylan is missing: {set(achievements).difference(Dylan)}")


if __name__ == "__main__":
    main()
