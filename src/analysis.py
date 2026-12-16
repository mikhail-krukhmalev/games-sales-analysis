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


def top_genre(genre_totals):
    best_genre = None
    best_sales = -1.0
    for genre, sales in genre_totals.items():
        if sales > best_sales:
            best_sales = sales
            best_genre = genre
    return best_genre, best_sales


if __name__ == "__main__":
    games = load_games()
    total = total_global_sales(games)
    avg = average_global_sales(games)
    genres = sales_by_genre(games)
    best_g, best_s = top_genre(genres)

    print(f"Строк в файле: {len(games)}")
    print(f"Общие мировые продажи: {total:.2f} млн")
    print(f"Средние продажи на игру: {avg:.2f} млн")
    print(f"Самый продаваемый жанр: {best_g} ({best_s:.2f} млн)")