from dotenv import load_dotenv

# Импорт библиотеки для работы с окружением.
import os

# Загрузка переменных из .env
load_dotenv()


def print_author():
    # Читаем значение AUTHOR из окружения
    author = os.getenv('AUTHOR')
    print(f"Автор проекта: {author}")


if __name__ == "__main__":
    print_author()