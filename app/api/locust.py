from locust import HttpUser, between, task


class TicketApiUser(HttpUser):
    host = "http://127.0.0.1:8000"
    wait_time = between(1, 3)

    @task(3)
    def check_health(self):
        with self.client.get(
            "/health",
            name="GET /health",
            catch_response=True,
        ) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(
                    f"{response.status_code}: {response.text}"
                )

    @task(2)
    def list_tickets(self):
        with self.client.get(
            "/tickets/",
            name="GET /tickets",
            catch_response=True,
        ) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(
                    f"{response.status_code}: {response.text}"
                )

    @task(1)
    def create_ticket(self):
        with self.client.post(
            "/tickets/",
            name="POST /tickets",
            json={
                "title": "Load Test Ticket",
                "priority": "medium",
            },
            catch_response=True,
        ) as response:
            if response.status_code == 201:
                response.success()
            else:
                response.failure(
                    f"{response.status_code}: {response.text}"
                )