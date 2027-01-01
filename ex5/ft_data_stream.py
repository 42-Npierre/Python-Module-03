import random
from typing import Generator


def gen_event() -> Generator[tuple[str, str], None, None]:
    players = ["Alice", "Bob", "dylan", "Charlie"]
    actions = ["run", "eat", "sleep", "grab",
               "move", "climb", "swim", "release"]
    while True:
        yield random.choice(players), random.choice(actions)


def consume_event(tuple_lst:
                  list[tuple[str, str]]
                  ) -> Generator[tuple[str, str], None, None]:
    for i in range(len(tuple_lst)):
        index = random.randint(0, len(tuple_lst) - 1)
        yield tuple_lst.pop(index)


def main() -> None:
    current_gen: Generator[tuple[str, str], None, None] = gen_event()
    current: tuple[str, str] = ("", "")
    tuple_lst: list[tuple[str, str]] = []
    for i in range(1000):
        current = next(current_gen)
        print(f"Event {i}: Player {current[0]} did action {current[1]}")
    for i in range(10):
        current = next(current_gen)
        tuple_lst.append(current)
    print(f"Built list of 10 events: {tuple_lst}")
    consume: Generator[tuple[str, str], None, None] = consume_event(tuple_lst)
    for i in range(len(tuple_lst)):
        item = next(consume)
        print(f"Got event from list: {item}")
        print(f"Remains in list: {tuple_lst}")


if __name__ == "__main__":
    main()
