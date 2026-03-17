import requests

BASE_URL = "https://titanic-ai-chat-agent.onrender.com"


def test_basic_query():
    response = requests.post(
        f"{BASE_URL}/chat",
        json={"message": "How many passengers were on the Titanic?"}
    )
    assert response.status_code == 200

    data = response.json()
    assert "answer" in data
    assert isinstance(data["answer"], str)


def test_chart_response():
    response = requests.post(
        f"{BASE_URL}/chat",
        json={"message": "Show histogram of Age"}
    )
    assert response.status_code == 200

    data = response.json()
    assert "chart" in data
    assert data["chart"] is not None


def test_invalid_input():
    response = requests.post(
        f"{BASE_URL}/chat",
        json={"message": ""}
    )
    assert response.status_code == 200