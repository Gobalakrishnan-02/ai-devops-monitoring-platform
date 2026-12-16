
# 1. Use an official Python base image
FROM python:3.12-slim

# 2. Set working directory inside container
WORKDIR /app

# 3. Copy requirements first
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy application files
COPY . .

# 6. Expose Flask application port
EXPOSE 5000

# 7. Start Flask application
CMD ["python", "app.py"]
