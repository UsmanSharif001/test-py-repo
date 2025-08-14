import random
from faker import Faker

fake = Faker()

def create_random_user():
    return {
        "id": random.randint(1, 1000),
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "birth_date": fake.date_of_birth(minimum_age=18, maximum_age=80).strftime("%Y-%m-%d"),
        "gender": random.choice(["Male", "Female"]),
        "email": fake.email(),
        "phonenumber": fake.phone_number(),
        "address": fake.address(),
        "nationality": fake.country(),
        "active": random.choice([True, False]),
        "github_username": fake.user_name()
    }

random_users = [create_random_user() for _ in range(10)]

# Valgfrit: Udskriv listen for at teste koden
if __name__ == "__main__":
    print(random_users)
