from fastapi import FastAPI
from database import engine, Base
from routers import users, holdings, portfolio

# Create all tables in the database
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Portfolio Tracker API")

app.include_router(users.router)
app.include_router(holdings.router)
app.include_router(portfolio.router)

@app.get("/")
def root():
    return {"message": "Portfolio Tracker API is running"}