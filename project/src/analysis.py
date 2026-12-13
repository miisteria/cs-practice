from pathlib import Path
from load_data import load_games

def average_price(games):
    total = 0

    for game in games:
        total += game["price"]

    return total / len(games)

def count_by_price_group(games):
    groups = {"Бесплатные": 0, "Платные": 0}

    for game in games:
        if game["price"] == 0:
            groups["Бесплатные"] += 1
        else:
            groups["Платные"] += 1

    return groups

def count_by_year(games):
    years = {}

    for game in games:
        year = int(game["release_date"][:4])

        if year not in years:
            years[year] = 0

        years[year] += 1

    return years

if __name__ == "__main__":
    project_folder = Path(__file__).resolve().parent.parent
    games = load_games(project_folder / "data" / "source.csv")

    print("Количество игр:", len(games))
    print("Средняя цена, GBP:", round(average_price(games), 2))

    groups = count_by_price_group(games)

    print("Бесплатных игр:", groups["Бесплатные"])
    print("Платных игр:", groups["Платные"])

    years = count_by_year(games)

    print("Количество игр по годам:")

    for year in sorted(years):
        print(year, "—", years[year])