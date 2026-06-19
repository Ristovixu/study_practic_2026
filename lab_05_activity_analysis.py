"""Тема 1.5: анализ CSV-журнала ассистента по времени суток."""

from pathlib import Path

import pandas as pd


SOURCE_FILE = Path("assistant_activity.csv")
REPORT_FILE = Path("activity_report.csv")


def part_of_day(time_value: str) -> str:
    hour = int(str(time_value).split(":", maxsplit=1)[0])
    if 6 <= hour < 12:
        return "утро"
    if 12 <= hour < 18:
        return "день"
    if 18 <= hour <= 23:
        return "вечер"
    return "ночь"


def build_report(events: pd.DataFrame) -> pd.DataFrame:
    prepared = events.copy()
    prepared["время_суток"] = prepared["время"].map(part_of_day)

    rows = []
    for period in ["утро", "день", "вечер"]:
        period_rows = prepared[prepared["время_суток"] == period]
        command_count = len(period_rows)
        error_count = int(period_rows["статус"].str.lower().eq("ошибка").sum())
        if command_count:
            popular_command = period_rows["команда"].mode().iloc[0]
        else:
            popular_command = "-"

        rows.append(
            {
                "время_суток": period,
                "всего_команд": command_count,
                "ошибок": error_count,
                "самая_частая_команда": popular_command,
            }
        )

    return pd.DataFrame(rows)


if __name__ == "__main__":
    log = pd.read_csv(SOURCE_FILE, encoding="utf-8")
    summary = build_report(log)
    summary.to_csv(REPORT_FILE, index=False, encoding="utf-8")

    print("Исходные события (фрагмент):")
    print(log.head(5).to_string(index=False))
    print()
    for item in summary.to_dict("records"):
        print(
            f"{item['время_суток'].capitalize()}: всего команд — {item['всего_команд']}; "
            f"ошибок — {item['ошибок']}; "
            f"самая частая команда — «{item['самая_частая_команда']}»"
        )
    print()
    print(f"Итоговая таблица сохранена в файл «{REPORT_FILE}»:")
    print(summary.to_string(index=False))
