import matplotlib.pyplot as plt
from load_data import load_games
from analysis import sales_by_genre, sales_by_year

def plot_genres(games):
    genres = sales_by_genre(games)
    sorted_genres = sorted(genres.items(), key=lambda x: x[1], reverse=True)
    names = [item[0] for item in sorted_genres]
    values = [item[1] for item in sorted_genres]

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(names, values, color="steelblue")
    ax.set_ylim(bottom=0)
    ax.set_title("Мировые продажи видеоигр по жанрам")
    ax.set_xlabel("Жанр")
    ax.set_ylabel("Продажи (млн копий)")
    ax.tick_params(axis="x", rotation=45)
    fig.savefig("charts/sales_by_genre.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

def plot_years(games):
    years = sales_by_year(games)
    x = list(years.keys())
    y = list(years.values())

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(x, y, marker="o", color="darkorange")
    ax.set_title("Динамика мировых продаж по годам")
    ax.set_xlabel("Год")
    ax.set_ylabel("Продажи (млн копий)")
    ax.grid(True)
    fig.savefig("charts/sales_by_year.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

def plot_distribution(games):
    sales = [g["global_sales"] for g in games]

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.hist(sales, bins=25, range=(0, 5), color="seagreen", edgecolor="black")
    ax.set_title("Распределение мировых продаж (до 5 млн копий)")
    ax.set_xlabel("Продажи (млн копий)")
    ax.set_ylabel("Количество игр")
    ax.grid(True)
    fig.savefig("charts/sales_distribution.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

def plot_na_vs_eu(games):
    na = [g["na_sales"] for g in games]
    eu = [g["eu_sales"] for g in games]

    fig, ax = plt.subplots(figsize=(8, 6))
    ax.scatter(na, eu, alpha=0.4, color="purple")
    ax.set_title("Зависимость продаж в Северной Америке и Европе")
    ax.set_xlabel("Продажи в NA (млн копий)")
    ax.set_ylabel("Продажи в EU (млн копий)")
    ax.grid(True)
    fig.savefig("charts/na_vs_eu.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

if __name__ == "__main__":
    data = load_games()
    plot_genres(data)
    plot_years(data)
    plot_distribution(data)
    plot_na_vs_eu(data)
    print("Графики сохранены в папку charts/")