import random


achievements = [
        'Crafting Genius',
        'World Savior',
        'Master Explorer',
        'Collector Supreme',
        'Untouchable',
        'Boss Slayer',
        'Crafting Genius',
        'Strategist',
        'World Savior',
        'Master Explorer',
        'Unstoppable',
        'Collector Supreme',
        'Untouchable',
        'Strategist',
        'Speed Runner',
        'Survivor',
        'Master Explorer',
        'Treasure Hunter',
        'First Steps',
        'Collector Supreme',
        'Untouchable',
        'Sharp Mind',
        'Strategist',
        'Speed Runner',
        'Unstoppable',
        'Untouchable',
        'Boss Slayer'
    ]


def gen_player_achievements() -> set:
    number = random.randint(1, len(achievements))
    player = set(random.sample(achievements, number))
    return (player)


if __name__ == "__main__":
    print("=== Achievement Tracker System ===\n")

    alice = gen_player_achievements()
    bob = gen_player_achievements()
    charlie = gen_player_achievements()
    dylan = gen_player_achievements()

    print(f"Player Alice: {alice}")
    print(f"Player Bob: {bob}")
    print(f"Player Charlie: {charlie}")
    print(f"Player Dylan: {dylan}\n")

    print("All distinct achievements: "
          f"{set.union(alice, bob, charlie, dylan)}\n")
    print("Common achievements:"
          f"{set.intersection(alice, bob, charlie, dylan)}\n")

    print(f"Only Alice has: {alice.difference(bob, charlie, dylan)}")
    print(f"Only Bob has: {bob.difference(alice, charlie, dylan)}")
    print(f"Only Charlie has: {charlie.difference(bob, alice, dylan)}")
    print(f"Only Dylan has: {dylan.difference(bob, charlie, alice)}\n")

    print(f"Alice is missing: {set(achievements).difference(alice)}")
    print(f"Bob is missing: {set(achievements).difference(bob)}")
    print(f"Charlie is missing: {set(achievements).difference(charlie)}")
    print(f"Dylan is missing: {set(achievements).difference(dylan)}")
