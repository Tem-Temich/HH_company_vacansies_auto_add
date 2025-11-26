import requests



def get_employer(employer_id: int) -> dict:
    url = f"https://api.hh.ru/employers/{employer_id}"

    response = requests.get(url)
    response.raise_for_status()

    data = response.json()

    return {
        "hh_id": int(data["id"]),
        "name": data["name"],
        "url": data.get("alternate_url"),   # безопасно, может отсутствовать
        "area": data["area"]["name"] if data.get("area") else None
    }


def get_vacancies(employer_id: int) -> list[dict]:
    url = "https://api.hh.ru/vacancies"
    params = {"employer_id": employer_id, "per_page": 100}

    response = requests.get(url, params=params)
    response.raise_for_status()

    data = response.json()
    vacancies_list = []

    for item in data["items"]:
        salary = item.get("salary")

        vacancies_list.append({
            "hh_id": int(item["id"]),
            "title": item["name"],
            "salary_from": salary["from"] if salary else None,
            "salary_to": salary["to"] if salary else None,
            "salary_currency": salary["currency"] if salary else None,
            "url": item["alternate_url"],
            "area": item["area"]["name"] if item.get("area") else None,
            "published_at": item["published_at"]
        })

    return vacancies_list
