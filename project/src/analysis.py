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

def positive_percent(game):
    positive = game["positive_ratings"]
    negative = game["negative_ratings"]
    total = positive + negative

    if total == 0:
        return None

    return positive / total * 100


def average_rating_by_group(games):
    totals = {"Бесплатные": 0, "Платные": 0}
    counts = {"Бесплатные": 0, "Платные": 0}

    for game in games:
        rating = positive_percent(game)

        if rating is None:
            continue

        if game["price"] == 0:
            group = "Бесплатные"
        else:
            group = "Платные"

        totals[group] += rating
        counts[group] += 1

    averages = {}

    for group in totals:
        if counts[group] > 0:
            averages[group] = totals[group] / counts[group]

    return averages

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

    ratings = average_rating_by_group(games)

    print("Средняя доля положительных отзывов:")

    for group in ratings:
        print(group, "—", round(ratings[group], 2), "%")

    best_group = max(ratings, key=ratings.get)

    print("Группа с наибольшей средней оценкой:", best_group)

    if "Бесплатные" in ratings and "Платные" in ratings:
        difference = ratings["Платные"] - ratings["Бесплатные"]

        print(
            "Разница: платные минус бесплатные —",
            round(difference, 2),
            "процентного пункта"
        )