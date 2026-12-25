import numpy as np


def numpy_analysis(rows):
    # Одномерный массив: ВВП на душу населения всех наблюдений.
    values = np.array([row["gdpPercap"] for row in rows])
    above_average = values[values > values.mean()]

    # Двумерный массив: население и ВВП на душу.
    table = np.array([[row["pop"], row["gdpPercap"]] for row in rows])

    return [
        "",
        "NumPy:",
        f"Форма массива: {values.shape}",
        f"Среднее: {values.mean():.2f}",
        f"Максимум: {values.max():.2f}",
        f"Значений выше среднего: {len(above_average)}",
        f"Форма таблицы: {table.shape}",
        "Первые три строки и два столбца (население, ВВП на душу):",
        np.array2string(table[:3, :2], precision=2, suppress_small=True),
    ]
