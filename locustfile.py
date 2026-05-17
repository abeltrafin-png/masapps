from locust import HttpUser, task

class MyUser(HttpUser):
    host = "http://127.0.0.1:5000"

    @task
    def index(self):
        self.client.get("/")