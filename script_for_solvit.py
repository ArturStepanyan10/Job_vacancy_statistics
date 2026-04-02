

import json
import requests

url = "https://api.hh.ru/vacancies"
query = {"text": "python", "per_page": 100, "page":0}
all_vacancies = []

page = 0
while True:
    query["page"] = page
    
    try:
        data = requests.get(url=url, params=query)
        
        items = data.json().get("items")
        
        if not items:
            raise Exception("Ответ на ваш запрос пришел пустым.")
        
        all_vacancies.extend(items)
            
    except requests.exceptions.Timeout:
        raise requests.exceptions.Timeout("Сервер долго отвечает.")

    except requests.exceptions.ConnectionError:
        raise requests.exceptions.ConnectionError("Нет соединения с сервером.")

    except requests.exceptions.HTTPError as e:
        raise requests.exceptions.HTTPError(f"HTTP ошибка: {e}")

    except requests.exceptions.RequestException as e:
        raise requests.exceptions.RequestException(f"Ошибка запроса: {e}")
    
    page += 1
    
    
    if page >= data.json().get("pages"):
        break
    
    with open("vacancies.json", "w", encoding="utf-8") as file:
        json.dump(all_vacancies, file, ensure_ascii=False, indent=4)
    


  
