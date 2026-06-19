"""Тема 1.4: категориальный столбец color и получение числовых кодов."""

import pandas as pd


def get_color_codes() -> list[int]:
    table = pd.DataFrame({"color": ["red", "green", "blue", "green", "red"]})
    color_type = pd.CategoricalDtype(categories=["red", "green", "blue"], ordered=True)
    table["color"] = table["color"].astype(color_type)
    return table["color"].cat.codes.to_list()


if __name__ == "__main__":
    print("Коды категорий:", "[" + " ".join(map(str, get_color_codes())) + "]")
