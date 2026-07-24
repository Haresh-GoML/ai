import cProfile
import requests


def run():
    for _ in range(100):
        response = requests.post(
            "http://127.0.0.1:8000/tickets/",
            json={
                "title": "Login issue",
                "priority": "high"
            },
        )

        print(response.status_code, response.text)

        assert response.status_code == 201


cProfile.run("run()")