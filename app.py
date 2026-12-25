from flask import Flask, render_template, request
import pandas as pd
from pathlib import Path

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    df = pd.read_csv(Path(__file__).parent / 'data/expenses.csv')
    category = request.form.get('category', 'All')

    if category != 'All':
        df = df[df.category == category]

    totals = df.groupby('category').amount.sum()
    highest_category = totals.idxmax() if not totals.empty else "No expenses"

    average_expense = df.amount.mean() if not df.empty else 0
    estimated_next_10 = average_expense * 10

    return render_template(
        'index.html',
        rows=totals.items(),
        total=df.amount.sum(),
        selected=category,
        highest_category=highest_category,
        average_expense=round(average_expense, 2),
        estimated_next_10=round(estimated_next_10, 2)
    )

if __name__ == '__main__':
    app.run()