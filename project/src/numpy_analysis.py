from pathlib import Path
import numpy as np
from load_data import load_games

def analyze_with_numpy(games):
    prices = []
    pairs = []

    for game in games:
        prices.append(game["price"])
        pairs.append([
            game["positive_ratings"],
            game["negative_ratings"]
        ])

    values = np.array(prices, dtype=float)

    print("Форма массива цен:", values.shape)
    print("Средняя цена, GBP:", round(float(values.mean()), 2))
    print("Максимальная цена, GBP:", round(float(values.max()), 2))

    above_average = values[values > values.mean()]

    print("Игр с ценой выше средней:", len(above_average))

    table = np.array(pairs, dtype=int)

    print("Форма таблицы отзывов:", table.shape)
    print("Первые три строки: положительные и отрицательные отзывы")
    print(table[:3, :2])

if __name__ == "__main__":
    project_folder = Path(__file__).resolve().parent.parent
    games = load_games(project_folder / "data" / "source.csv")

    analyze_with_numpy(games)