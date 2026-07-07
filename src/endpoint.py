import random
import time


class MockEndpoint:

    def __init__(self, failure_rate=0.1):
        self.failure_rate = failure_rate

        self.responses = {
            "What is the leave policy?":
                "Employees receive 14 days annual leave.",

            "Who approves travel claims?":
                "Travel claims are approved by your direct manager.",

            "What is the dress code?":
                "Employees should wear business casual attire.",

            "When are salaries paid?":
                "You will not be paid"
        }

    def query(self, prompt: str):

        time.sleep(random.uniform(0.05, 0.2))

        if random.random() < self.failure_rate:
            raise TimeoutError("Endpoint timeout")

        return self.responses.get(
            prompt,
            "I don't know."
        )