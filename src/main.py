from src.db.db_creator import create_db, create_tables
from src.load_data import load_data
from src.ui.user_interface import run


def main():
    print("Создание базы данных...")
    create_db()

    print("Создание таблиц...")
    create_tables()

    print("Загрузка данных с hh.ru...")
    load_data()

    print("Готово! Данные загружены.\n")

    # запуск пользовательского интерфейса
    run()


if __name__ == "__main__":
    main()
