from src.db.config import get_db_config
import psycopg2

class DBManager:
    def __init__(self) -> None:
        config = get_db_config()
        self.conn = psycopg2.connect(
            host=config.host,
            user=config.user,
            password=config.password,
            port=config.port,
            dbname=config.dbname,
        )
        self.conn.autocommit = True
        self.cur = self.conn.cursor()

    def insert_employer(self, employer: dict) -> int:
        # тут делаешь INSERT INTO employers (...) VALUES (...)
        # и возвращаешь employer_id из БД (PRIMARY KEY)
        query = """
                INSERT INTO employers (hh_id, name, url, area)
                VALUES (%s, %s, %s, %s)
                ON CONFLICT (hh_id) DO UPDATE SET name = EXCLUDED.name
                RETURNING employer_id;
            """
        self.cur.execute(
            query,
            (
                employer["hh_id"],
                employer["name"],
                employer["url"],
                employer["area"]
            )
        )

        employer_id = self.cur.fetchone()[0]
        return employer_id

    def insert_vacancy(self, vacancy: dict, employer_id: int) -> None:
        query = """
            INSERT INTO vacancies (
                hh_id, employer_id, title,
                salary_from, salary_to, salary_currency,
                url, area, published_at
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (hh_id) DO NOTHING;
        """

        self.cur.execute(
            query,
            (
                vacancy["hh_id"],
                employer_id,
                vacancy["title"],
                vacancy["salary_from"],
                vacancy["salary_to"],
                vacancy["salary_currency"],
                vacancy["url"],
                vacancy["area"],
                vacancy["published_at"]
            )
        )

    def get_companies_and_vacancies_count(self):
        query = """
            SELECT e.name, COUNT(v.vacancy_id)
            FROM employers e
            LEFT JOIN vacancies v ON e.employer_id = v.employer_id
            GROUP BY e.name
            ORDER BY e.name;
        """
        self.cur.execute(query)
        return self.cur.fetchall()

    def get_all_vacancies(self):
        query = """
            SELECT e.name, v.title, v.salary_from, v.salary_to, v.url
            FROM vacancies v
            JOIN employers e ON v.employer_id = e.employer_id;
        """
        self.cur.execute(query)
        return self.cur.fetchall()

    def get_avg_salary(self):
        query = """
            SELECT AVG((salary_from + salary_to) / 2.0)
            FROM vacancies
            WHERE salary_from IS NOT NULL AND salary_to IS NOT NULL;
        """
        self.cur.execute(query)
        return self.cur.fetchone()[0]

    def get_vacancies_with_higher_salary(self):
        query = """
            SELECT title, salary_from, salary_to, url
            FROM vacancies
            WHERE (salary_from + salary_to) / 2.0 >
                (SELECT AVG((salary_from + salary_to) / 2.0)
                 FROM vacancies
                 WHERE salary_from IS NOT NULL AND salary_to IS NOT NULL);
        """
        self.cur.execute(query)
        return self.cur.fetchall()

    def get_vacancies_with_keyword(self, keyword: str):
        query = """
            SELECT title, url
            FROM vacancies
            WHERE title ILIKE %s;
        """
        self.cur.execute(query, (f"%{keyword}%",))
        return self.cur.fetchall()