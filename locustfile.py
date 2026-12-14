from locust import HttpUser, task, between
import os

API_VERSION = os.getenv("API_VERSION", "v1")


class BookingUser(HttpUser):
    wait_time = between(1, 3)

    @task
    def create_booking(self):
        self.client.post(
            f"/{API_VERSION}/bookings",
            json={
                "student_id": 101,
                "seat_id": 5,
                "time_slot": "10:00-12:00"
            },
            name=f"/{API_VERSION}/bookings"
        )