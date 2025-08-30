# ACEest Fitness & Gym - DevOps Assignment

A simple **Flask** web app that lets you add workouts and view them. It includes **Pytest** unit tests, a **Dockerfile**, and a **GitHub Actions** workflow that builds the Docker image and **runs tests inside the image on every push**.

---

## Endpoints
- `GET /` → health/info
- `POST /add_workout` → body: `{ "workout": "Running", "duration": 30 }`
- `GET /workouts` → list all workouts

---

## Run Locally

```bash
# 1) Create & activate a virtual environment (optional but recommended)
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate

# 2) Install deps
pip install -r requirements.txt

# 3) Start the app
python ACEest_Fitness.py
# Visit http://127.0.0.1:5000/
```

### Quick test with curl
```bash
curl -X POST http://127.0.0.1:5000/add_workout -H "Content-Type: application/json" -d "{"workout":"Yoga","duration":20}"
curl http://127.0.0.1:5000/workouts
```

---

## Run Tests Locally
```bash
pytest -v
```

---

## Docker

```bash
# Build the image
docker build -t aceest-fitness-app .

# Run the container
docker run -p 5000:5000 aceest-fitness-app

# (Optional) Run the tests inside the image
docker run --rm aceest-fitness-app pytest -v
```

---

## GitHub Actions (CI/CD)

The workflow in `.github/workflows/main.yml`:
1. Builds the Docker image on every push / PR.
2. Runs **Pytest inside the built image**.

Check the **Actions** tab in your GitHub repo to see green runs.
