# Portfolio Tracker API

A RESTful backend API for tracking a personal stock portfolio, built with Python, FastAPI, and PostgreSQL on Linux (Ubuntu/WSL).

## Overview

This project simulates the backend of a wealth management application. Users can manage stock holdings, and retrieve a financial summary of their portfolio including total amount invested and number of positions held.

## Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.12 |
| Framework | FastAPI |
| Database | PostgreSQL 16 |
| ORM | SQLAlchemy |
| Environment | Linux (Ubuntu/WSL) |

## Features

- Create and retrieve users
- Add and delete stock holdings
- Retrieve all holdings for a user
- Calculate total portfolio value and position count
- Input validation and error handling via Pydantic schemas
- Auto-generated interactive API docs (Swagger UI)

## Database Schema

Three normalized tables with foreign key relationships:

```
users
├── id (PK)
├── name
└── email (unique)

stocks
├── id (PK)
├── ticker (unique)
└── company_name

holdings
├── id (PK)
├── user_id (FK → users)
├── stock_id (FK → stocks)
├── quantity
├── purchase_price
└── purchase_date
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/users/` | Create a new user |
| GET | `/users/{user_id}` | Get a user by ID |
| POST | `/holdings/` | Add a stock holding |
| GET | `/holdings/{user_id}` | Get all holdings for a user |
| DELETE | `/holdings/{holding_id}` | Remove a holding |
| GET | `/portfolio/summary/{user_id}` | Get portfolio summary |

## Getting Started

### Prerequisites
- Python 3.12+
- PostgreSQL
- Linux / WSL (Ubuntu)

### Setup

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/portfolio-tracker.git
cd portfolio-tracker

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install fastapi uvicorn sqlalchemy psycopg2-binary "pydantic[email]"
```

### Database Setup

```bash
sudo service postgresql start
sudo -u postgres psql
```

```sql
CREATE DATABASE portfolio_tracker;
CREATE USER portfolio_user WITH PASSWORD 'password123';
GRANT ALL PRIVILEGES ON DATABASE portfolio_tracker TO portfolio_user;
GRANT ALL ON SCHEMA public TO portfolio_user;
\q
```

### Run the API

```bash
uvicorn main:app --reload
```

Visit **http://127.0.0.1:8000/docs** for the interactive Swagger UI.

## Project Structure

```
portfolio_tracker/
├── main.py          # App entry point, table creation
├── database.py      # PostgreSQL connection and session
├── models.py        # SQLAlchemy ORM models (OOP)
├── schemas.py       # Pydantic validation schemas
└── routers/
    ├── users.py     # User endpoints
    ├── holdings.py  # Holdings endpoints
    └── portfolio.py # Portfolio summary endpoint
```