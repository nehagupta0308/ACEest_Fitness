import pytest
from ACEest_Fitness import app, workouts

@pytest.fixture(autouse=True)
def clear_state():
    workouts.clear()
    yield
    workouts.clear()

def test_home():
    client = app.test_client()
    resp = client.get("/")
    assert resp.status_code == 200
    assert b"ACEest Fitness and Gym" in resp.data

def test_add_workout_success():
    client = app.test_client()
    resp = client.post("/add_workout", json={"workout": "Running", "duration": 30})
    assert resp.status_code == 201
    assert b"added successfully" in resp.data
    # verify it shows up
    list_resp = client.get("/workouts")
    assert list_resp.status_code == 200
    assert b"Running" in list_resp.data

def test_add_workout_missing_fields():
    client = app.test_client()
    resp = client.post("/add_workout", json={"workout": "Yoga"})
    assert resp.status_code == 400
    assert b"required" in resp.data

def test_add_workout_invalid_duration():
    client = app.test_client()
    resp = client.post("/add_workout", json={"workout": "Cycling", "duration": "abc"})
    assert resp.status_code == 400
    assert b"number" in resp.data

def test_no_workouts_message():
    client = app.test_client()
    resp = client.get("/workouts")
    assert resp.status_code == 200
    assert b"No workouts logged yet" in resp.data
