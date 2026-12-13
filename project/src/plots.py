from pathlib import Path
import matplotlib.pyplot as plt

from load_data import load_games
from analysis import count_by_year, average_rating_by_group

def plot_releases(games, charts_folder):
    counts = count_by_year(games)
    years = sorted(counts)
    amounts = []

    for year in years:
        amounts.append(counts[year])

    fig, ax = plt.subplots(figsize=(9, 4))

    ax.plot(years, amounts, marker="o", color="purple")

    ax.set_title("Выпуски хоррор-игр по годам в выборке")
    ax.set_xlabel("Год выпуска")
    ax.set_ylabel("Количество игр")
    ax.set_xticks(years)
    ax.tick_params(axis="x", labelrotation=45)
    ax.grid(True, alpha=0.3)

    fig.tight_layout()
    fig.savefig(charts_folder / "01_releases.png", dpi=160)
    plt.close(fig)

def plot_ratings(games, charts_folder):
    ratings = average_rating_by_group(games)

    groups = list(ratings.keys())
    values = list(ratings.values())

    fig, ax = plt.subplots(figsize=(8, 4))

    bars = ax.bar(groups, values, color=["teal", "purple"])
    ax.bar_label(bars, fmt="%.2f", padding=3)

    ax.set_title("Отзывы о бесплатных и платных хоррор-играх")
    ax.set_xlabel("Тип игры по цене")
    ax.set_ylabel("Средняя доля положительных отзывов, %")
    ax.set_ylim(0, 100)

    fig.tight_layout()
    fig.savefig(charts_folder / "02_ratings.png", dpi=160)
    plt.close(fig)

if __name__ == "__main__":
    project_folder = Path(__file__).resolve().parent.parent
    games = load_games(project_folder / "data" / "source.csv")

    charts_folder = project_folder / "charts"
    charts_folder.mkdir(exist_ok=True)

    plot_releases(games, charts_folder)
    plot_ratings(games, charts_folder)

    print("Первые два графика сохранены в project/charts")