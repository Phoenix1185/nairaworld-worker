FROM python:3.11-slim

# Install system dependencies for SeleniumBase and Chromium
RUN apt-get update && apt-get install -y \
    wget \
    curl \
    unzip \
    gnupg \
    ca-certificates \
    libglib2.0-0 \
    libnss3 \
    libgconf-2-4 \
    libfontconfig1 \
    libxrender1 \
    libxtst6 \
    libxi6 \
    libatk1.0-0 \
    libcups2 \
    libxcomposite1 \
    libxcursor1 \
    libxdamage1 \
    libxrandr2 \
    libgbm1 \
    libasound2 \
    libpangocairo-1.0-0 \
    libpango-1.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Install SeleniumBase and its drivers
RUN pip install --no-cache-dir seleniumbase
RUN sbase install chromedriver

# Set working directory
WORKDIR /app

# Copy the worker script
COPY nairaworld_worker.py .

# Command to run the worker
CMD ["python", "nairaworld_worker.py"]
