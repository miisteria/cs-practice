import csv
from pathlib import Path

def load_games(path):
    games = []

    with open(path, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            row["price"] = float(row["price"])
            row["positive_ratings"] = int(row["positive_ratings"])
            row["negative_ratings"] = int(row["negative_ratings"])
            games.append(row)

    return games

if __name__ == "__main__":
    project_folder = Path(__file__).resolve().parent.parent
    path = project_folder / "data" / "source.csv"

    games = load_games(path)

    print("Прочитано игр:", len(games))
    print("Первая игра:", games[0]["name"])
    print("Цена первой игры, GBP:", games[0]["price"])