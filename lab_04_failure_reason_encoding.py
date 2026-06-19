"""Тема 1.4: кодирование причин обращений через pandas."""

import pandas as pd


def load_requests() -> pd.DataFrame:
    return pd.DataFrame(
        [
            ("Анна", "Манипулятор", "Нет связи"),
            ("Иван", "Контроллер", "Требуется калибровка"),
            ("Петр", "Датчик", "Сбой питания"),
            ("Анна", "Манипулятор", "Сбой питания"),
            ("Иван", "Датчик", "Нет связи"),
            ("Ольга", "Контроллер", "Требуется обновление"),
            ("Анна", "Датчик", "Ошибка датчика"),
            ("Юлия", "Манипулятор", "Нет связи"),
        ],
        columns=["Оператор", "Оборудование", "Причина"],
    )


def encode_reasons(table: pd.DataFrame) -> pd.DataFrame:
    normalized = {
        "Нет связи": "connection",
        "Требуется калибровка": "calibration",
        "Сбой питания": "power",
        "Требуется обновление": "update",
    }
    result = table.copy()
    result["Код причины"] = result["Причина"].map(normalized).fillna("other")
    result["Код причины (число)"] = pd.factorize(result["Код причины"])[0]
    return result


if __name__ == "__main__":
    pd.set_option("display.max_columns", None)
    pd.set_option("display.width", 120)

    encoded = encode_reasons(load_requests())
    print("Таблица обращений с кодированием")
    print(encoded.to_string(index=False))
    print()
    print("Частота обращений по типу причины")
    print(encoded["Код причины"].value_counts().to_string())
    print()
    print("One-hot-кодирование")
    print(pd.get_dummies(encoded["Код причины"], prefix="Reason").to_string(index=False))
