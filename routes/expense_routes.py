from fastapi import APIRouter, HTTPException
from models import Expense

router = APIRouter()

# Temporary in-memory list to store expenses
expenses = []
expense_counter = 1

@router.post("/expenses")
def add_expense(expense: Expense):
    global expense_counter
    expense.id = expense_counter
    expense_counter += 1
    expenses.append(expense)
    return {"message": "Expense added successfully!", "data": expense}

@router.get("/expenses")
def get_all_expenses():
    return {"total_expenses": len(expenses), "data": expenses}

@router.get("/expenses/{expense_id}")
def get_expense_by_id(expense_id: int):
    for e in expenses:
        if e.id == expense_id:
            return e
    raise HTTPException(status_code=404, detail="Expense not found")

@router.put("/expenses/{expense_id}")
def update_expense(expense_id: int, updated_expense: Expense):
    for index, e in enumerate(expenses):
        if e.id == expense_id:
            expenses[index].title = updated_expense.title
            expenses[index].category = updated_expense.category
            expenses[index].amount = updated_expense.amount
            return {"message": "Expense updated successfully!"}
    raise HTTPException(status_code=404, detail="Expense not found")

@router.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int):
    for e in expenses:
        if e.id == expense_id:
            expenses.remove(e)
            return {"message": "Expense deleted successfully!"}
    raise HTTPException(status_code=404, detail="Expense not found")

@router.get("/expenses/total")
def get_total_spent():
    total = sum(e.amount for e in expenses)
    return {"total_spent": total}

@router.get("/expenses/category/{category}")
def filter_by_category(category: str):
    filtered = [e for e in expenses if e.category.lower() == category.lower()]
    return {"count": len(filtered), "data": filtered}
