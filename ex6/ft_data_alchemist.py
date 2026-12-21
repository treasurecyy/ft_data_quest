import random


if __name__ == "__main__":
    print("=== Game Data Alchemist ===")
    players = ["Alice", "bob", "Charlie", "dylan",
               "Emma", "Gregory", "john", "kevin", "Liam"]
    print(f"Initial list of players: {players}")
    capitalized_players = [name.capitalize() for name in players]
    print(f"New list with all names capitalized: {capitalized_players}")
    only_cap_players = [name for name in players
                        if name[0] >= "A" and name[0] <= "Z"]
    print(f"New list of capitalized names only: {only_cap_players}")

    scores = {name: random.randint(1, 1000) for name in capitalized_players}
    print("Score dict: ", scores)
    avg_score = round(sum(scores.values()) / len(scores), 2)
    print("Score average is ", avg_score)
    abv_avg_scores = {name: scores[name]
                      for name in scores
                      if scores[name] > avg_score}
    print("High scores: ", abv_avg_scores)
