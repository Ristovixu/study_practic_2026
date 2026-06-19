"""Тема 1.6: получение трех популярных фильмов через Kinopoisk API Unofficial."""

import os

import requests


API_URL = "https://kinopoiskapiunofficial.tech/api/v2.2/films/collections"
API_KEY_ENV = "KINOPOISK_API_KEY"


def request_popular_movies(api_key: str) -> list[dict]:
    params = {"type": "TOP_POPULAR_MOVIES", "page": 1}
    headers = {"X-API-KEY": api_key}
    response = requests.get(API_URL, params=params, headers=headers, timeout=45)
    response.raise_for_status()

    payload = response.json()
    return payload.get("items") or payload.get("films") or []


def print_movie(number: int, movie: dict) -> None:
    title = movie.get("nameRu") or movie.get("nameEn") or "Название отсутствует"
    year = movie.get("year") or "год не указан"
    description = movie.get("description") or movie.get("shortDescription")
    rating = movie.get("ratingKinopoisk")

    print(f"{number}. {title} ({year})")
    if rating is None:
        print("   Рейтинг: отсутствует в ответе API.")
    else:
        print(f"   Рейтинг Кинопоиска: {rating}")

    if description:
        print(f"   Описание: {description.strip()}")
    else:
        print("   Описание: отсутствует в ответе API.")
    print()


if __name__ == "__main__":
    key = os.environ.get(API_KEY_ENV, "").strip()
    if not key:
        print(f"Для запуска задайте переменную окружения {API_KEY_ENV}.")
    else:
        try:
            movies = request_popular_movies(key)
        except requests.RequestException as error:
            print("Ошибка при обращении к API:", error)
        else:
            if not movies:
                print("В ответе API нет списка фильмов.")
            else:
                print("Три первых фильма из подборки «популярное»:\n")
                for index, item in enumerate(movies[:3], start=1):
                    print_movie(index, item)
