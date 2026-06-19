"""Тема 1.7: график стоимости Bitcoin по данным из JSON-файла."""

import json
from datetime import datetime, timezone
from pathlib import Path

import matplotlib.dates as mdates
import matplotlib.pyplot as plt


DATA_FILE = Path("bitcoin_prices.json")


def load_prices(path: Path) -> tuple[list[datetime], list[float]]:
    points = json.loads(path.read_text(encoding="utf-8"))
    dates = [datetime.fromtimestamp(item["ts"], tz=timezone.utc) for item in points]
    prices = [float(item["price"]) for item in points]
    return dates, prices


def print_summary(dates: list[datetime], prices: list[float]) -> tuple[int, int]:
    min_index = prices.index(min(prices))
    max_index = prices.index(max(prices))

    print("Краткая аналитическая справка по данным из JSON:")
    print(f"  минимальная цена: {prices[min_index]:,.0f} USD ({dates[min_index].date()});")
    print(f"  максимальная цена: {prices[max_index]:,.0f} USD ({dates[max_index].date()});")
    print(f"  последняя точка: {prices[-1]:,.0f} USD ({dates[-1].date()}).")
    print()
    return min_index, max_index


def draw_chart(dates: list[datetime], prices: list[float], min_index: int, max_index: int) -> None:
    figure, axis = plt.subplots(figsize=(10, 5))
    axis.plot(dates, prices, color="darkorange", marker="o", linewidth=2)
    axis.scatter(dates[min_index], prices[min_index], color="crimson", s=80, label="Минимум")
    axis.scatter(dates[max_index], prices[max_index], color="seagreen", s=80, label="Максимум")

    axis.annotate(f"min {prices[min_index]:,.0f}", (dates[min_index], prices[min_index]), xytext=(10, -20), textcoords="offset points")
    axis.annotate(f"max {prices[max_index]:,.0f}", (dates[max_index], prices[max_index]), xytext=(10, 12), textcoords="offset points")

    locator = mdates.AutoDateLocator(minticks=4, maxticks=6)
    axis.xaxis.set_major_locator(locator)
    axis.xaxis.set_major_formatter(mdates.ConciseDateFormatter(locator))
    axis.set_title("Динамика стоимости Bitcoin")
    axis.set_xlabel("Дата")
    axis.set_ylabel("Цена, USD")
    axis.grid(True, alpha=0.35)
    axis.legend()
    figure.autofmt_xdate()
    figure.tight_layout()
    figure.savefig("bitcoin_dynamics.png", dpi=200)
    plt.show()


if __name__ == "__main__":
    chart_dates, chart_prices = load_prices(DATA_FILE)
    lowest, highest = print_summary(chart_dates, chart_prices)
    draw_chart(chart_dates, chart_prices, lowest, highest)
