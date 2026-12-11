# Wiremit Transfer Service

Welcome to the first version of Wiremit's transfer service, built for the Graduate Trainee (Engineering) take-home practical.

## Focus Area
I chose to focus primarily on **Backend Engineering** and **DevOps**. 
* **Backend**: I prioritized clean, RESTful API design using FastAPI for automatic data validation (ensuring amounts are strictly between $10 and $1000 before hitting the database) and robust error handling (using correct HTTP status codes like 409 for state conflicts).
* **DevOps**: I focused on a seamless "one-command" developer experience using Docker Compose, ensuring the database schema and seed data load automatically without manual intervention.

## How to Start the Service
You only need **Docker** and **Docker Compose** installed.

1. Clone the repository and navigate to the folder.
2. Ensure Docker Desktop is running.
3. Run: `docker-compose up --build`
4. The API will be available at `http://localhost:8000`. You can view the interactive Swagger documentation at `http://localhost:8000/docs`.

## How to Run Tests
To run the automated unit and integration tests locally:
```bash
pip install -r requirements.txt
pytest