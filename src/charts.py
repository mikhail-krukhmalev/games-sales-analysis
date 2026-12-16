import matplotlib.pyplot as plt
from load_data import load_games
from analysis import sales_by_genre, sales_by_year


def sales_by_platform(games):
    totals = {}
    for game in games:
        platform = game["platform"]
        totals[platform] = totals.get(platform, 0.0) + game["global_sales"]
    return totals


def plot_genres(games):
    genres = sales_by_genre(games)
    sorted_genres = sorted(genres.items(), key=lambda x: x[1], reverse=True)
    names = [item[0] for item in sorted_genres]
    values = [item[1] for item in sorted_genres]

    plt.figure(figsize=(10, 5))
    plt.bar(names, values, color="steelblue")
    plt.title("Мировые продажи видеоигр по жанрам")
    plt.xlabel("Жанр")
    plt.ylabel("Продажи (млн копий)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("charts/sales_by_genre.png")
    plt.close()


def plot_years(games):
    years = sales_by_year(games)
    x = list(years.keys())
    y = list(years.values())

    plt.figure(figsize=(10, 5))
    plt.plot(x, y, marker="o", color="darkorange")
    plt.title("Динамика мировых продаж по годам")
    plt.xlabel("Год")
    plt.ylabel("Продажи (млн копий)")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("charts/sales_by_year.png")
    plt.close()


def plot_top_platforms(games):
    platforms = sales_by_platform(games)
    top10 = sorted(platforms.items(), key=lambda x: x[1], reverse=True)[:10]
    top10.reverse()
    names = [item[0] for item in top10]
    values = [item[1] for item in top10]

    plt.figure(figsize=(10, 5))
    plt.barh(names, values, color="seagreen")
    plt.title("Топ-10 платформ по мировым продажам")
    plt.xlabel("Продажи (млн копий)")
    plt.ylabel("Платформа")
    plt.tight_layout()
    plt.savefig("charts/top_platforms.png")
    plt.close()


def plot_na_vs_eu(games):
    na = [g["na_sales"] for g in games]
    eu = [g["eu_sales"] for g in games]

    plt.figure(figsize=(8, 6))
    plt.scatter(na, eu, alpha=0.4, color="purple")
    plt.title("Зависимость продаж в Северной Америке и Европе")
    plt.xlabel("Продажи в NA (млн копий)")
    plt.ylabel("Продажи в EU (млн копий)")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("charts/na_vs_eu.png")
    plt.close()


if __name__ == "__main__":
    data = load_games()
    plot_genres(data)
    plot_years(data)
    plot_top_platforms(data)
    plot_na_vs_eu(data)
    print("Графики сохранены в папку charts/")