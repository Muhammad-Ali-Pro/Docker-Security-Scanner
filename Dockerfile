# Use a secure, lightweight Python image
FROM python:3.9-alpine

# Metadata for GTV-ready professional profile
LABEL maintainer="Farhan"
LABEL version="1.0"
LABEL description="Security Log Monitor for Financial Systems"

# Create a secure working directory
WORKDIR /usr/app

# Copy only the necessary script
COPY app.py .

# Security Best Practice: Run as a non-privileged user
RUN adduser -D scanner_user
USER scanner_user

# Execution command
CMD ["python", "app.py"]
