import requests

def test_ai_api_response():
    url = "https://api.example-ai.com/v1/generate"  # заміни на свою нейросітку
    payload = {"prompt": "Напиши короткий текст про BJJ"}
    headers = {"Authorization": "Bearer YOUR_API_KEY"}

    response = requests.post(url, json=payload, headers=headers)

    # Перевірка доступності
    assert response.status_code == 200, "API недоступне"

    data = response.json()

    # Перевірка наявності тексту у відповіді
    assert "text" in data, "Відповідь не містить тексту"
    assert len(data["text"].strip()) > 0, "AI повернуло пустий текст"
