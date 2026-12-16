from load_data import load_games


def total_global_sales(games):
    total = 0.0
    for game in games:
        total += game["global_sales"]
    return total


def average_global_sales(games):
    return total_global_sales(games) / len(games)


def sales_by_genre(games):
    totals = {}
    for game in games:
        genre = game["genre"]
        totals[genre] = totals.get(genre, 0.0) + game["global_sales"]
    return totals


def top_item(totals):
    best_key = None
    best_val = -1.0
    for key, val in totals.items():
        if val > best_val:
            best_val = val
            best_key = key
    return best_key, best_val


def sales_by_year(games):
    totals = {}
    for game in games:
        year = game["year"]
        if year is not None:
            totals[year] = totals.get(year, 0.0) + game["global_sales"]
    return dict(sorted(totals.items()))


def sales_for_platform(games, platform_name):
    total = 0.0
    for game in games:
        if game["platform"] == platform_name:
            total += game["global_sales"]
    return total


def average_eu_share(games):
    shares = []
    for game in games:
        if game["global_sales"] > 0:
            shares.append(game["eu_sales"] / game["global_sales"] * 100)
    return sum(shares) / len(shares)


def save_answers(lines, filepath="results/answers.txt"):
    with open(filepath, "w", encoding="utf-8") as file:
        file.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    games = load_games()
    total = total_global_sales(games)
    avg = average_global_sales(games)
    genres = sales_by_genre(games)
    best_genre, best_genre_sales = top_item(genres)
    years = sales_by_year(games)
    best_year, best_year_sales = top_item(years)
    ps3_sales = sales_for_platform(games, "PS3")
    x360_sales = sales_for_platform(games, "X360")
    eu_share = average_eu_share(games)

    lines = [
        f"Строк в файле: {len(games)}",
        f"Общие мировые продажи: {total:.2f} млн копий",
        f"Средние продажи на игру: {avg:.2f} млн копий",
        f"Самый продаваемый жанр: {best_genre} ({best_genre_sales:.2f} млн копий)",
        f"Пиковый год по продажам: {best_year} ({best_year_sales:.2f} млн копий)",
        f"Продажи в 2006 году: {years[2006]:.2f} млн копий",
        f"Продажи в 2010 году: {years[2010]:.2f} млн копий",
        f"Сравнение платформ: PS3 ({ps3_sales:.2f} млн) vs X360 ({x360_sales:.2f} млн)",
        f"Средняя доля продаж в Европе: {eu_share:.2f}%",
    ]

    for line in lines:
        print(line)

    save_answers(lines)