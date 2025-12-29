# FastAPI & Pytest Learning Project

This project is for studying and deepening knowledge in **FastAPI** and **pytest**.

## What you'll learn

- FastAPI basics and async programming
- Testing with pytest (unit and integration tests)
- API design and documentation
- Service layer patterns

## Tech Stack

- FastAPI
- Pytest
- Pydantic
- Uvicorn

## Project Structure

```
app/
├── main.py       # API routes
├── schemas.py    # Data models
└── service.py    # Business logic

tests/
├── test_api.py     # API tests
└── test_service.py # Service tests
```

## Getting Started

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the app:
```bash
uvicorn app.main:app --reload
```

3. Check the docs at: http://localhost:8000/docs

4. Run tests:
```bash
pytest -v
```

## API Endpoints

- `POST /items/` - Create item
- `GET /items/` - List items  
- `PUT /items/{id}` - Update item
- `DELETE /items/{id}` - Delete item

## Testing

Two types of tests:
- **Service tests**: Test business logic directly
- **API tests**: Test HTTP endpoints with TestClient

Each test is isolated and uses fixtures for clean state.