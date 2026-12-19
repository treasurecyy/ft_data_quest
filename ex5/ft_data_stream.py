import typing
import random


players = ["alice", "bob", "charlie", "dylan"]
actions = ["swim", "move", "climb", "grab", "use",
           "run", "release", "swim", "grab"]


def gen_event(players: list, actions: list
              ) -> typing.Generator[tuple, None, None]:
    while True:
        name = random.choice(players)
        action = random.choice(actions)
        yield (name, action)


gen = gen_event(players, actions)
print(type(gen))
print(next(gen))
print(next(gen))


def consume_event(events: list) -> typing.Generator[tuple, None, None]:
    while events:
        index = random.randrange(len(events))
        event = events[index]
        events[:] = events[:index] + events[index + 1:]
        yield (event)


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===")
    for i in range(1000):
        player = next(gen)[0]
        action = next(gen)[1]
        print(f"Event {i}: "
              f"Player {player} did action {action}")

    events = []
    for i in range(10):
        events.append(next(gen))
    print("Built list of 10 events: ", events)

    for event in consume_event(events):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {events}")
