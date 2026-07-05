import mysql.connector
import pandas as pd 
from datetime import datetime
import matplotlib.pyplot as plt



conn = mysql.connector.connect(
    host = 'localhost',
    user = 'root',
    password = '',
    database = 'expense_tracker',
)
cursor = conn.cursor()



expenses = []

def add_expense():
    date = input("Enter date (YYYY-MM-DD):")
    category = input("Enter category :")
    amount = float(input("Enter amount :"))
    description = input("Description(optional)")
    
    cursor.execute("""
               INSERT INTO expenses(date, category, amount, description)
               VALUES(%s, %s, %s, %s)    
                   """, (date, category, amount, description))
    
    conn.commit()
    print("Expenses added successfully!")
    
    
def view_summary():
    query = "SELECT * FROM expenses"
    df = pd.read_sql(query, conn)
    
    print(df.columns)
    print(df.head())
    
    if df.empty:
        print("No expenses yet!")
        return
    
    print("\n === Expense summary ===")
    print(f"Toatal spent : {df.sum():.2f} Rs")
    
    
    print("\nSpending by Category :")
    print(df.groupby('Category') .sum().sort_values(ascending=False))
    

def visualize():
    df = pd.read_sql("SELECT * FROM expenses", conn)

    if df.empty:
        print("No data to show!")
        return

    spending = df.groupby("category")["amount"].sum()

    spending.plot(kind="bar")

    plt.title("Expenses by Category")
    plt.xlabel("Category")
    plt.ylabel("Amount (Rs)")
    plt.tight_layout()
    plt.show()
    
    
    
while True: 
    print("\n=== Expense Analyzer ===")
    print("1. Add Expense")
    print("2. View Summary")
    print("3. Show Chart")
    print("4. Exit")
    
    choice = input("Choose an option :")
    
    if choice == "1":
        add_expense()
    elif choice == "2":
        view_summary()
    elif choice == "3":
        visualize()
    if choice == "4":
        conn.close()
        print("Goodbye!")
        break
