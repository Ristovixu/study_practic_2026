"""Тема 1.3: консольный мини-ассистент с проверкой имени, возраста и e-mail."""


def ask_name() -> str:
    while True:
        try:
            value = input("Введите имя: ").strip()
            if value == "":
                raise ValueError("имя не должно быть пустым")
        except ValueError as error:
            print("Ошибка:", error)
        else:
            return value


def ask_age() -> int:
    while True:
        try:
            value = int(input("Введите возраст: "))
            if not 5 <= value <= 120:
                raise ValueError("возраст должен быть от 5 до 120")
        except ValueError as error:
            print("Ошибка:", error)
        else:
            return value


def ask_email() -> str:
    while True:
        try:
            value = input("Введите e-mail: ").strip()
            if "@" not in value or "." not in value:
                raise ValueError("e-mail должен содержать @ и .")
        except ValueError as error:
            print("Ошибка:", error)
        else:
            return value


def main() -> None:
    try:
        user_name = ask_name()
        user_age = ask_age()
        user_email = ask_email()
    except KeyboardInterrupt:
        print("\nДиалог прерван пользователем.")
    else:
        print(f"Данные приняты: {user_name}, {user_age} лет, {user_email}")
    finally:
        print("Диалог завершен.")


if __name__ == "__main__":
    main()
