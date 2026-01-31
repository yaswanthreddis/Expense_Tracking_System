from fastapi import FastAPI
import db_helper
from datetime import date 
from typing import List
from pydantic import BaseModel

class Expense(BaseModel):
    amount:float
    category:str
    notes:str

class ExpenseSummary(BaseModel):
    category: str
    amount: int
    amount_pct: int




app=FastAPI()

@app.get("/expenses/by-date/{expense_date}",response_model=List[Expense])
def get_expense(expense_date:date):
    expense=db_helper.fetch_expense_for_date(expense_date)
    return expense

@app.post('/expenses/{expense_date}')
def add_or_update_expenses(expense_date:date,expenses:List[Expense]):
    db_helper.delete_expense_for_date(expense_date)
    for expense in expenses:
        db_helper.insert_expense(expense_date,expense.amount,expense.category,expense.notes)
    return "Expense Insert Successfully"

@app.get("/expenses/summary", response_model=List[ExpenseSummary])
def get_expense_summary(start_date: date, end_date: date):
    summary = db_helper.fetch_expense_summary(start_date, end_date)
    return summary

@app.get("/expenses/summary/by-month")
def get_expense_summary_by_month():
    summary_by_month = db_helper.fetch_expense_summary_by_month()
    return summary_by_month

