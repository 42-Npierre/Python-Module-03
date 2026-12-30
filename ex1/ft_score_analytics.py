import sys


def ft_score_analytics() -> list[int]:
    score_list = []
    for arg in sys.argv[1:]:
        try:
            int(arg)
        except ValueError:
            print(f"Invalid parameter: '{arg}'")
        else:
            score_list.append(int(arg))
    return score_list


def main() -> None:
    print("=== Player Score Analytics ===")
    argv_nb = len(sys.argv)
    score_list = ft_score_analytics()
    if (not score_list):
        print("No scores provided. Usage: "
              "python3 ft_score_analytics.py <score1> <score2> ...")
        return
    total_score = sum(score_list)
    print(f"Scores processed: {score_list}")
    print(f"Total players: {argv_nb - 1}")
    print(f"Total score: {total_score}")
    print(f"Average score: {total_score / (argv_nb - 1)}")
    print(f"High score: {max(score_list)}")
    print(f"Low score: {min(score_list)}")
    print(f"Score range: {max(score_list) - min(score_list)}")


if __name__ == "__main__":
    main()
