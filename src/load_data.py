import csv


def load_games(filepath="data/source.csv"):
    games = []
    with open(filepath, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            year_str = row["Year"].strip()
            year = int(year_str) if year_str.isdigit() else None

            games.append({
                "name": row["Name"],
                "platform": row["Platform"],
                "year": year,
                "genre": row["Genre"],
                "publisher": row["Publisher"],
                "na_sales": float(row["NA_Sales"]),
                "eu_sales": float(row["EU_Sales"]),
                "jp_sales": float(row["JP_Sales"]),
                "other_sales": float(row["Other_Sales"]),
                "global_sales": float(row["Global_Sales"]),
            })
    return games


if __name__ == "__main__":
    data = load_games()
    print("Загружено строк:", len(data))
    print("Первая игра:", data[0])