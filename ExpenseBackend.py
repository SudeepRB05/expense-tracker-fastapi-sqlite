from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.responses import FileResponse
import sqlite3

app = FastAPI()

conn = sqlite3.connect("expenses.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    amount REAL NOT NULL,
    category TEXT NOT NULL
)
""")

conn.commit()


class Expense(BaseModel):
    id: int
    title: str
    amount: float
    category: str


@app.get("/")
def home():
    return {"message": "Expense Tracker is running!"}


@app.get("/app")
def expense_app():
    return FileResponse("index.html")


@app.get("/expenses")
def get_expenses():
    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()

    expenses = []

    for row in rows:
        expenses.append({
            "id": row[0],
            "title": row[1],
            "amount": row[2],
            "category": row[3]
        })

    return {"expenses": expenses}


@app.post("/expenses")
def add_expense(expense: Expense):
    cursor.execute(
        "INSERT INTO expenses (id, title, amount, category) VALUES (?, ?, ?, ?)",
        (
            expense.id,
            expense.title,
            expense.amount,
            expense.category
        )
    )

    conn.commit()

    return {"message": "Expense added successfully!"}


@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int):
    cursor.execute(
        "DELETE FROM expenses WHERE id = ?",
        (expense_id,)
    )

    conn.commit()

    return {"message": "Expense deleted successfully!"}


@app.get("/total")
def get_total():
    cursor.execute("SELECT SUM(amount) FROM expenses")
    result = cursor.fetchone()

    total = result[0]

    if total is None:
        total = 0

    return {"total": total}


@app.get("/category/{category_name}")
def get_category_total(category_name: str):
    cursor.execute(
        "SELECT SUM(amount) FROM expenses WHERE LOWER(category) = LOWER(?)",
        (category_name,)
    )

    result = cursor.fetchone()
    total = result[0]

    if total is None:
        total = 0

    return {
        "category": category_name,
        "total": total
    }