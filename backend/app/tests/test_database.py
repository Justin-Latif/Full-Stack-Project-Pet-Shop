import requests
import sqlite3
import os

BASE_URL = "http://localhost:5000"
DB_PATH = os.path.join(os.path.dirname(__file__), "../data/database.db")


def test_add_pet_and_check_db():
    pet_data = {
        "name": "TestDog",
        "breed": "TestBreed",
        "age": 4,
        "location": "TestVille"
    }
    res = requests.post(f"{BASE_URL}/", json=pet_data)
    assert res.status_code == 201

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM pets WHERE name = ?", (pet_data["name"],))
    row = cursor.fetchone()
    assert row is not None
    conn.close()


def test_submit_application_and_check_db():
    application_data = {
        "user_id": 1,
        "animal_id": 1
    }
    res = requests.post(f"{BASE_URL}/application", json=application_data)
    assert res.status_code == 201

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM applications WHERE user_id=? AND pet_id=?", (1, 1))
    row = cursor.fetchone()
    assert row is not None
    conn.close()
