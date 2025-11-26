from src.db.db_manager import DBManager

def run():
    db = DBManager()

    while True:
        print("\n1 — Компании и кол-во вакансий")
        print("2 — Все вакансии")
        print("3 — Средняя зарплата")
        print("4 — Вакансии выше средней")
        print("5 — Поиск по слову")
        print("0 — Выход")

        choice = input("Выберите опцию: ")

        if choice == "1":
            print(db.get_companies_and_vacancies_count())
        elif choice == "2":
            print(db.get_all_vacancies())
        elif choice == "3":
            print(db.get_avg_salary())
        elif choice == "4":
            print(db.get_vacancies_with_higher_salary())
        elif choice == "5":
            keyword = input("Введите слово: ")
            print(db.get_vacancies_with_keyword(keyword))
        elif choice == "0":
            break