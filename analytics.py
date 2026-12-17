import pandas as pd
import plotly.express as px


# Category-wise expense chart
def category_chart(df):

    category_data = df.groupby(
        "Category", as_index=False
    )["Amount"].sum()

    fig = px.pie(
        category_data,
        names="Category",
        values="Amount",
        title="Category-wise Expenses",
        hole=0.4
    )

    return fig


# Daily spending chart
def daily_chart(df):

    daily_data = df.groupby(
        "Date", as_index=False
    )["Amount"].sum()

    daily_data = daily_data.sort_values("Date")

    fig = px.line(
        daily_data,
        x="Date",
        y="Amount",
        title="Daily Spending Trend",
        markers=True
    )

    return fig


# Monthly spending chart
def monthly_chart(df):

    data = df.copy()

    data["Date"] = pd.to_datetime(data["Date"])

    data["Month"] = data["Date"].dt.strftime("%Y-%m")

    monthly_data = data.groupby(
        "Month", as_index=False
    )["Amount"].sum()

    fig = px.bar(
        monthly_data,
        x="Month",
        y="Amount",
        title="Monthly Spending Analysis",
        text_auto=True
    )

    return fig


# Savings rate calculation
def calculate_savings_rate(income, expenses):

    if income <= 0:
        return None

    savings = income - expenses

    savings_rate = (savings / income) * 100

    return round(savings_rate, 2)


# Highest spending category
def highest_category(df):

    if df.empty:
        return None

    category_data = df.groupby("Category")["Amount"].sum()

    return category_data.idxmax()


# Average transaction amount
def average_expense(df):

    if df.empty:
        return 0

    return round(df["Amount"].mean(), 2)