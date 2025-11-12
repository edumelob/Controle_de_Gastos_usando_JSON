import json
from utils import load_json, save_json
from datetime import datetime

DATA_PATH = "data/expenses.json"

def add_expense(category, description, value):
    expenses = load_json(DATA_PATH)
    new_expense = {
        "id": len(expenses) + 1,
        "category": category,
        "description": description,
        "value": value,
        "date": datetime.now().strftime("%d/%m/%Y %H:%M")
    }
    expenses.append(new_expense)
    save_json(DATA_PATH, expenses)
    print(f"Gasto registrado: R$ {value:.2f} em {category}")

def list_expenses():
    expenses = load_json(DATA_PATH)
    if not expenses:
        print("Nenhum gasto encontrado.")
        return
    print("\n--- Lista de Gastos ---")
    for e in expenses:
        print(f"{e['id']}. [{e['category']}] {e['description']} - R$ {e['value']:.2f} ({e['date']})")

def total_expenses():
    expenses = load_json(DATA_PATH)
    total = sum(e['value'] for e in expenses)
    print(f"\n💰 Total gasto: R$ {total:.2f}")

def filter_by_category(category):
    expenses = load_json(DATA_PATH)
    filtered = [e for e in expenses if e["category"].lower() == category.lower()]
    if not filtered:
        print(f"Nenhum gasto encontrado na categoria '{category}'.")
        return
    print(f"\n--- Gastos na categoria: {category} ---")
    for e in filtered:
        print(f"{e['id']}. {e['description']} - R$ {e['value']:.2f}")
    total = sum(e["value"] for e in filtered)
    print(f"Subtotal da categoria: R$ {total:.2f}")
