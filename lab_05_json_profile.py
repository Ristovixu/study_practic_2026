"""Тема 1.5: сохранение и чтение словаря в формате JSON."""

import json
from pathlib import Path


PROFILE_FILE = Path("data.json")


def save_profile(path: Path) -> None:
    profile = {"name": "Иван", "age": 25, "city": "Москва"}
    path.write_text(json.dumps(profile, ensure_ascii=False, indent=2), encoding="utf-8")


def read_profile(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    save_profile(PROFILE_FILE)
    result = read_profile(PROFILE_FILE)
    print("Результат:", result)
