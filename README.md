# Simple Security Log Analyzer (Dockerized)

I created this project to practice Python scripting for security automation and containerization. 

It’s a basic log parser that scans system events for specific threat keywords (CRITICAL/WARNING/FAIL) and alerts the user. This is a foundational project to demonstrate how to move security scripts from a local machine into a secure Docker container.

## What it does:
* Reads a list of mock system logs.
* Filters out high-risk events using Python logic.
* Runs inside a lightweight Docker container for portability.

## Why it's built this way:
* **Base Image:** Used `python:3.9-alpine` to keep the image size small.
* **Security:** Added a non-root user in the Dockerfile so the script doesn't run with admin privileges (standard industry practice).
* **Automation:** Simple build and run commands.

## How to use it:
To build:
`docker build -t log-scanner:v1 .`

To run:
`docker run log-scanner:v1`

---
*This is Lab 01 of my Cloud Security learning journey.*
