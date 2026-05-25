FROM python:3.11-slim

WORKDIR /app

# Install system dependencies if your data tools need them
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and optimize pip to avoid timeouts
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir --default-timeout=100 -r requirements.txt

# Copy the rest of your application code

COPY . .

# Expose the internal container port (Streamlit defaults to 8501)
EXPOSE 8501

# Start the Streamlit server
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]