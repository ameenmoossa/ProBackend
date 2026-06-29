# ProManage Backend (FastAPI)

This is the backend for the ProManage application, built with FastAPI, SQLAlchemy, and PostgreSQL.

## Prerequisites
- Python 3.12+
- PostgreSQL server

## Setup Instructions

1. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure the Database:**
   Create a PostgreSQL database (e.g., `nexr`). Ensure your `.env` file or environment variables contain the correct `DATABASE_URL`:
   ```env
   DATABASE_URL=postgresql+psycopg://postgres:postgres@localhost:5432/nexr
   JWT_SECRET=supersecretkey
   ```

4. **Run Migrations:**
   ```bash
   alembic upgrade head
   ```

5. **Start the Server:**
   ```bash
   python run.py
   ```
   The API will be running at `http://localhost:5000/api`. You can view the interactive documentation at `http://localhost:5000/api/openapi.json` and Swagger UI at `http://localhost:5000/docs`.
