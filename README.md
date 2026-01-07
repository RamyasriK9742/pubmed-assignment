
# PubMed Full-Stack Application (Nginx + Docker Compose)

## Architecture
- FastAPI backend
- React frontend (Vite build)
- Nginx serving static frontend and proxying API
- Docker Compose orchestration

## Run Everything
docker-compose up --build

Frontend:
http://localhost:3000

Backend API:
http://localhost:8000

## API Examples
curl -X POST "http://localhost:8000/api/v1/search?query=cancer&page=1"
curl "http://localhost:8000/api/v1/details?ids=38648671"
