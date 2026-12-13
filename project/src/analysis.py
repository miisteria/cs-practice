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

    groups = count_by_price_group(games)
    years = count_by_year(games)
    ratings = average_rating_by_group(games)

    best_group = max(ratings, key=ratings.get)
    busiest_year = max(years, key=years.get)

    lines = [
        f"Количество игр: {len(games)}",
        f"Средняя цена, GBP: {average_price(games):.2f}",
        f"Бесплатных игр: {groups['Бесплатные']}",
        f"Платных игр: {groups['Платные']}",
        "",
        "Количество игр по годам:"
    ]

    for year in sorted(years):
        lines.append(f"{year} — {years[year]}")

    lines.append(
        f"Больше всего выпусков: {busiest_year} — "
        f"{years[busiest_year]} игр"
    )

    lines.append("")
    lines.append("Средняя доля положительных отзывов:")

    for group in ratings:
        lines.append(f"{group} — {ratings[group]:.2f}%")

    lines.append(
        f"Группа с наибольшей средней оценкой: {best_group}"
    )

    if "Бесплатные" in ratings and "Платные" in ratings:
        difference = ratings["Платные"] - ratings["Бесплатные"]

        lines.append(
            f"Разница: платные минус бесплатные — "
            f"{difference:.2f} процентного пункта"
        )

    text = "\n".join(lines)

    print(text)

    results_folder = project_folder / "results"
    results_folder.mkdir(exist_ok=True)

    output_path = results_folder / "answers.txt"
    output_path.write_text(text + "\n", encoding="utf-8")