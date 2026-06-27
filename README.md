# Expense Tracker

A full-stack Expense Tracker application built using FastAPI, SQLite, HTML, and JavaScript.

## Features

- Add Expenses
- View Expenses
- Delete Expenses
- Calculate Total Spending
- Calculate Spending by Category
- Store Data in SQLite Database

## Tech Stack

- Python
- FastAPI
- SQLite
- HTML
- JavaScript
- Git
- GitHub

## API Endpoints

- GET /expenses
- POST /expenses
- DELETE /expenses/{id}
- GET /total
- GET /category/{category_name}

## How to Run

1. Open terminal
2. Navigate to the project folder
3. Run:

uvicorn ExpenseBackend:app --reload

4. Open:

http://127.0.0.1:8000/app

## Project Structure

Project-03-Expense-Tracker
├── ExpenseBackend.py
├── index.html
├── expenses.db
└── README.md