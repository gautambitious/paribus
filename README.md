# Hospital Bulk Processing System

A FastAPI-based system for bulk processing hospital data.

## Technical Stack

- **Framework**: FastAPI with Uvicorn
- **Database**: SQLite with SQLAlchemy (v1.4+) and aiosqlite for async support
- **HTTP Client**: httpx for async external API calls
- **Settings**: pydantic-settings for configuration management
- **Testing**: pytest and pytest-asyncio

## Project Structure

```
hospital/
├── src/
│   ├── __init__.py
│   ├── main.py          # FastAPI application entry point
│   └── config.py        # Configuration with validation
├── tests/
│   └── __init__.py
├── requirements.txt     # Python dependencies
├── .env.example        # Example environment variables
├── .gitignore
└── README.md
```

## Setup

1. Create a virtual environment:

   ```bash
   python -m venv venv
   source venv/bin/activate  # On macOS/Linux
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file based on `.env.example`:

   ```bash
   cp .env.example .env
   ```

4. Run the application:

   ```bash
   uvicorn src.main:app --reload
   ```

5. Access the API documentation:
   - Swagger UI: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc

## Configuration

The application validates the following settings:

- `BASE_URL`: https://hospital-directory.onrender.com/docs
- `DATABASE_URL`: sqlite+aiosqlite:///./hospitals.db

## Testing

Run tests with:

```bash
pytest
```
