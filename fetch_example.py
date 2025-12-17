import requests
import json

def fetch_user_data(user_id: int):
    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"
    
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()  # Проверка на ошибки HTTP
        data = response.json()
        
        print(f"Данные пользователя ID {user_id}:")
        print(f"Имя: {data.get('name')}")
        print(f"Email: {data.get('email')}")
        print(f"Город: {data.get('address', {}).get('city')}")
        
        return data
    except requests.exceptions.RequestException as e:
        print(f"Ошибка при запросе: {e}")
        return None

if __name__ == "__main__":
    user_data = fetch_user_data(1)
    
    if user_data:
        print("\nПолные данные в формате JSON:")
        print(json.dumps(user_data, indent=2, ensure_ascii=False))