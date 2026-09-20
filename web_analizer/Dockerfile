# Use the official Playwright image which includes Python and all browser system dependencies
FROM mcr.microsoft.com/playwright/python:v1.44.0-jammy

# Set the working directory
WORKDIR /app

# Copy requirements and install them
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the script into the container
COPY analyzer.py .

# Set the entrypoint so the container runs the script by default
ENTRYPOINT ["python", "analyzer.py"]

# Default command if no URL is provided
CMD ["https://example.com"]

