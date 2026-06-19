"""Тема 1.6: GET-запрос к jsonplaceholder и вывод JSON как словаря Python."""

import requests


API_URL = "https://jsonplaceholder.typicode.com/todos/1"


def get_todo() -> dict:
    response = requests.get(API_URL, timeout=30)
    response.raise_for_status()
    return response.json()


if __name__ == "__main__":
    try:
        todo = get_todo()
    except requests.RequestException as error:
        print("Ошибка запроса:", error)
    else:
        print("Результат:", todo)
