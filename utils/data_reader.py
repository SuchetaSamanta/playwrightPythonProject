import json
import time

def get_registration_data():
    with open("data/registration_data.json", "r") as file:
        data = json.load(file)

    first_names = ["John", "Jane", "Robert", "Alice", "Sarah", "Michael"]
    last_names = ["Doe", "Smith", "Johnson", "Brown", "Wilson", "Taylor"]
    occupations = ["Engineer", "Student", "Doctor", "Scientist"]
    genders = ["Male", "Female"]

    timestamp = int(time.time() * 1000)

    for index, user in enumerate(data):
        user["fname"] = first_names[index % len(first_names)]
        user["lname"] = last_names[index % len(last_names)]
        user["occupation"] = occupations[index % len(occupations)]
        user["gender"] = genders[index % len(genders)]

        user["email"] = f"user{timestamp}{index}@test.com"
        user["phone"] = str(timestamp + index)[-10:]

    return data