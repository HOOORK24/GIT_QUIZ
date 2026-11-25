import requests
from django.conf import settings


def get_yandex_gpt_response(prompt):

    url = "https://llm.api.cloud.yandex.net/foundationModels/v1/completion"

    headers = {
        "Authorization": f"Api-Key {settings.YANDEX_GPT_API_KEY}",
        "Content-Type": "application/json",
    }

    data = {
        "modelUri": f"gpt://{settings.YANDEX_GPT_FOLDER_ID}/yandexgpt-lite",
        "completionOptions": {
            "stream": False,
            "temperature": 0.6,
            "maxTokens": 2000
        },
        "messages": [
            {
                "role": "user",
                "text": prompt
            }
        ]
    }

    print(f"URL: {url}")
    print(f"Folder ID: {settings.YANDEX_GPT_FOLDER_ID}")
    print(f"Prompt: {prompt}")

    try:
        response = requests.post(url, headers=headers, json=data, timeout=30)
        print(f"Status code: {response.status_code}")
        print(f"Response: {response.text[:500]}")

        if response.status_code == 200:
            result = response.json()
            if "result" in result:
                return result["result"].get("alternatives", [{}])[0].get("message", {}).get("text", "Нет ответа")
            else:
                return str(result)
        else:
            return f"Ошибка API: {response.status_code} - {response.text}"

    except requests.exceptions.RequestException as e:
        print(f"RequestException: {e}")
        return f"Ошибка соединения: {e}"
    except Exception as e:
        print(f"Exception: {e}")
        return f"Ошибка: {e}"