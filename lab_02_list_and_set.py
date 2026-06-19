"""Тема 1.2: работа со списком, сортировкой и множеством уникальных значений."""


def prepare_numbers() -> tuple[list[int], set[int]]:
    values = [5, 3, 8, 5, 2, 3, 9, 1]
    values.append(7)
    ordered_values = sorted(values)
    unique_values = set(ordered_values)
    return ordered_values, unique_values


if __name__ == "__main__":
    numbers, unique_numbers = prepare_numbers()
    print("Отсортированный список:", numbers)
    print("Множество уникальных значений:", unique_numbers)
