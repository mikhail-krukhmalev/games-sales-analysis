import numpy as np
from load_data import load_games

def run_numpy_analysis():
    games = load_games()

    global_sales = np.array([g["global_sales"] for g in games])
    na_sales = np.array([g["na_sales"] for g in games])
    eu_sales = np.array([g["eu_sales"] for g in games])
    jp_sales = np.array([g["jp_sales"] for g in games])

    mean_val = global_sales.mean()
    median_val = np.median(global_sales)
    std_val = np.std(global_sales)
    min_val = np.min(global_sales)
    max_val = global_sales.max()
    p90_val = np.percentile(global_sales, 90)

    above_average = global_sales[global_sales > mean_val]
    hits_count = int(np.sum(global_sales > 1.0))
    corr_na_eu = np.corrcoef(na_sales, eu_sales)[0, 1]
    corr_na_jp = np.corrcoef(na_sales, jp_sales)[0, 1]

    table = np.array([[g["na_sales"], g["eu_sales"]] for g in games])

    lines = [
        f"Форма массива global_sales: {global_sales.shape}",
        f"Среднее (mean): {mean_val:.2f} млн",
        f"Медиана (median): {median_val:.2f} млн",
        f"Стандартное отклонение (std): {std_val:.2f} млн",
        f"Минимум / Максимум: {min_val:.2f} / {max_val:.2f} млн",
        f"90-й перцентиль: {p90_val:.2f} млн",
        f"Игр выше среднего: {len(above_average)}",
        f"Игр с продажами > 1 млн: {hits_count}",
        f"Корреляция продаж NA и EU: {corr_na_eu:.3f}",
        f"Корреляция продаж NA и JP: {corr_na_jp:.3f}",
        f"Форма таблицы (NA, EU): {table.shape}",
        f"Первые 3 строки таблицы:\n{table[:3, :2]}",
    ]

    for line in lines:
        print(line)

    with open("results/numpy_stats.txt", "w", encoding="utf-8") as file:
        file.write("\n".join(lines) + "\n")

if __name__ == "__main__":
    run_numpy_analysis()