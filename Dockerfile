# Use a slim Python image for a lightweight container.
FROM python:3.11-slim

# Set working directory inside the container.
WORKDIR /app

# Copy dependency file first to leverage Docker layer caching.
COPY app/requirements.txt /app/requirements.txt

# Install project dependencies.
RUN pip install --no-cache-dir -r /app/requirements.txt

# Copy the application source code.
COPY app /app/app

# Expose API port for local and Kubernetes access.
EXPOSE 5000

# Run FastAPI with uvicorn on port 5000.
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "5000"]
