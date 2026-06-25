# FastAPI CRUD Project

A simple user management system built with FastAPI, SQLAlchemy, and PostgreSQL, containerized with Docker.

## Features
- Full CRUD operations (Create, Read, Update, Delete)
- PostgreSQL database integration
- Data validation with Pydantic
- Docker support

## Tech Stack
- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- Docker

## Running the project
\`\`\`bash
docker build -t fastapi-uygulamam .
docker run -p 8000:8000 fastapi-uygulamam
\`\`\`

API documentation available at: `http://localhost:8000/docs`