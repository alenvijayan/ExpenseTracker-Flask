from flask import Flask, render_template, request, redirect
import sqlite3
from datetime import datetime

app = Flask(__name__)

# Function to connect to the database
def get_db_connection():
    conn = sqlite3.connect("expenses.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    expenses = conn.execute("SELECT * FROM expenses ORDER BY date DESC").fetchall()
    conn.close()
    return render_template("index.html", expenses=expenses)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        amount = request.form['amount']
        category = request.form['category']
        description = request.form['description']
        date = request.form['date']

        conn = get_db_connection()
        conn.execute("INSERT INTO expenses (amount, category, description, date) VALUES (?, ?, ?, ?)",
                     (amount, category, description, date))
        conn.commit()
        conn.close()

        return redirect('/')
    
    return render_template("add.html")

@app.route('/summary')
def summary():
    conn = get_db_connection()
    monthly_data = conn.execute("""
        SELECT SUBSTR(date, 1, 7) AS month, SUM(amount) AS total
        FROM expenses
        GROUP BY month
        ORDER BY month DESC
    """).fetchall()
    conn.close()
    return render_template("summary.html", data=monthly_data)

if __name__ == "__main__":
    app.run(debug=True)
