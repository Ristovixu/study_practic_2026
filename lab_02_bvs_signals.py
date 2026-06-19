"""Тема 1.2: анализ точек БВС через словари, списки, кортежи и множества."""

from random import Random


def make_measurements(amount: int = 10) -> list[dict[str, int]]:
    generator = Random(12)
    rows = []
    for _ in range(amount):
        power = generator.randint(1, 100)
        rows.append(
            {
                "power": power,
                "noise": generator.randint(0, power),
                "angle": generator.randint(0, 359),
            }
        )
    return rows


def extract_signal_info(rows: list[dict[str, int]]) -> tuple[list[tuple[int, int]], set[int], int, int]:
    signal_pairs = []
    for row in rows:
        signal_pairs.append((row["power"] - row["noise"], row["angle"]))

    angles = {angle for _, angle in signal_pairs}
    strengths = [strength for strength, _ in signal_pairs]
    return signal_pairs, angles, max(strengths), min(strengths)


if __name__ == "__main__":
    measurements = make_measurements()
    signals, unique_angles, strongest, weakest = extract_signal_info(measurements)

    print("Первоначальные данные с БВС:", measurements)
    print()
    print("Сигналы: (signal, angle):", signals)
    print("Уникальные углы:", unique_angles)
    print("Максимальный сигнал:", strongest)
    print("Минимальный сигнал:", weakest)
