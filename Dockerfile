# I chose the lightweight official Python 3.11 image as the base.
FROM python:3.11-slim

# I set /app as the working directory in the container.
WORKDIR /app

# I copy the requirements first so Docker can reuse this layer when only the code changes.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# I copy the application code into the container.
COPY . .

# I configured the container to start the FastAPI app with Uvicorn on port 8000.
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]