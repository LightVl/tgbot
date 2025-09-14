import requests
import json
import secret

url = 'https://llm.api.cloud.yandex.net/foundationModels/v1/completion'
headers = {
    "Content-Type": "application/json",
    "Authorization": secret
}
json_payload = {
  "modelUri": "gpt://b1g1giklso9sedgbd4so/yandexgpt-lite/rc",
  "completionOptions": {
    "stream": False,
    "temperature": 0.6,
    "maxTokens": 2000
  },
  "messages": [
    {
      "role": "system",
      "text": "Ты бот, предоставляющий информацию о мероприятиях. Используй инструмент get_events для получения данных."
    },
    {
      "role": "user",
      "text": "Какие мероприятия проходят в Москве через неделю, если сегодня 14 сентября 2025 года?"
    }
  ],
  "tools": [
    {
      "type": "function",
      "function": {
        "name": "get_events",
        "description": "Получает список мероприятий по городу и дате.",
        "parameters": {
          "type": "object",
          "properties": {
            "city": {
              "type": "string",
              "description": "Город, в котором проходят мероприятия."
            },
            "date": {
              "type": "string",
              "description": "Дата мероприятия в формате YYYY-MM-DD (необязательно)."
            }
          },
          "required": ["city"]
        }
      }
    }
  ]
}

# Send the POST request with JSON data
response = requests.post(url, json=json_payload, headers=headers)

if response.status_code == 200:
    print("POST request with JSON successful!")
    print(response.json())
else:
    print(f"POST request failed with status code: {response.status_code}")
    print(response.text)

def parse_event(response):
  data = json.loads(response.text)
  role = data['result']['alternatives'][0]['message']['role']
  # сюда подставить правильные значения вывода когда будут, а парсер готов
  print(role)

parse_event(response)