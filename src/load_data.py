from src.api.hh_api import get_employer, get_vacancies
from src.db.db_manager import DBManager

EMPLOYER_IDS = [
    1740,   # Яндекс
    3529,   # Тинькофф
    2180,   # Сбер
    15478,  # Ozon
    4219,   # МТС
    3776,   # Газпром нефть
    67611,  # Wildberries
    78638,  # Авито
    3127,   # Альфа-банк
]

def load_data():
    db = DBManager()

    for hh_id in EMPLOYER_IDS:
        employer = get_employer(hh_id)
        employer_db_id = db.insert_employer(employer)

        vacancies = get_vacancies(hh_id)
        for vac in vacancies:
            db.insert_vacancy(vac, employer_db_id)