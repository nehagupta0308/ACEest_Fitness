FROM python:3.10-slim

WORKDIR /app

# Install dependencies first for better caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application
COPY . .

EXPOSE 5000

# Default command runs the Flask app; CI will override this to run pytest
CMD ["python", "ACEest_Fitness.py"]
