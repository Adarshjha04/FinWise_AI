import streamlit as st
import pandas as pd

from streamlit_option_menu import option_menu
from datetime import date
from pathlib import Path
from ai_engine import extract_expenses

from database import (
    create_table,
    add_expense,
    get_expenses,
    delete_expense,
    save_monthly_settings,
    get_monthly_settings,
    get_settings_history
)

from chatbot import (
    build_financial_context,
    financial_chat
)

from analytics import (
    category_chart,
    daily_chart,
    monthly_chart,
    calculate_savings_rate,
    highest_category,
    average_expense
)

st.set_page_config(
    page_title="FinWise AI",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)


# Load custom CSS
def load_css():

    css_path = Path(__file__).with_name("style.css")

    if css_path.exists():

        with open(css_path, encoding="utf-8") as file:

            st.markdown(
                f"<style>{file.read()}</style>",
                unsafe_allow_html=True
            )


load_css()


# Initialize database
create_table()


# Initialize session state
if "ai_expenses" not in st.session_state:
    st.session_state.ai_expenses = []

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# Retrieve monthly settings
current_month = date.today().strftime("%Y-%m")

income, budget = get_monthly_settings(current_month)


# Retrieve expenses
expenses = get_expenses()

df = pd.DataFrame(
    expenses,
    columns=["ID", "Description", "Amount", "Category", "Date"]
)


# Filter current month's expenses
monthly_df = df[
    df["Date"].astype(str).str.startswith(current_month)
]


# Financial calculations
total_expenses = int(monthly_df["Amount"].sum())

savings = income - total_expenses

savings_rate = calculate_savings_rate(income, total_expenses)


# Retrieve income and budget history
settings_history = get_settings_history()

history_df = pd.DataFrame(
    settings_history,
    columns=["ID", "Month", "Income", "Budget", "Updated At"]
)

# Sidebar Navigation
with st.sidebar:

    st.title("💰 FinWise AI")

    st.caption("Your AI Personal Finance Assistant")

    st.divider()

    page = option_menu(
        menu_title="MAIN MENU",

        options=[
            "Dashboard",
            "Add Expense",
            "AI Expense Entry",
            "Financial Analytics",
            "Budget Tracker",
            "Transaction History",
            "Download Reports",
            "AI Assistant",
            "Settings"
        ],

        icons=[
            "speedometer2",
            "plus-circle",
            "stars",
            "bar-chart-line",
            "bullseye",
            "clock-history",
            "download",
            "chat-dots",
            "gear"
        ],

        menu_icon="grid",
        default_index=0,

        styles={
            "container": {
                "padding": "8px",
                "background-color": "#151E2E"
            },

            "icon": {
                "font-size": "19px"
            },

            "menu-title": {
                "font-size": "13px",
                "color": "#94A3B8",
                "font-weight": "600"
            },

            "nav-link": {
                "font-size": "15px",
                "text-align": "left",
                "margin": "7px 0px",
                "padding": "13px 12px",
                "border-radius": "8px",
                "color": "#CBD5E1",
                "--hover-color": "#243244"
            },

            "nav-link-selected": {
                "background-color": "#164E45",
                "color": "#34D399",
                "font-weight": "600"
            }
        }
    )

    st.divider()

    st.caption("FinWise AI v1.0")

# Dashboard
if page == "Dashboard":

    st.title("📊 Financial Dashboard")

    st.caption(date.today().strftime("%B %Y"))

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Income", f"₹{income:,}")

    col2.metric("Total Expenses", f"₹{total_expenses:,}")

    col3.metric("Remaining Income", f"₹{savings:,}" if income > 0 else "N/A")

    col4.metric("Savings Rate", f"{savings_rate}%" if savings_rate is not None else "N/A")

    st.divider()

    if not monthly_df.empty:

        chart1, chart2 = st.columns(2)

        with chart1:
            st.plotly_chart(category_chart(monthly_df), use_container_width=True)

        with chart2:
            st.plotly_chart(daily_chart(monthly_df), use_container_width=True)

    else:

        st.info("Add expenses to view your financial dashboard.")

    st.divider()

    st.subheader("Monthly Budget Overview")

    if budget > 0:

        budget_used = total_expenses / budget

        st.progress(min(budget_used, 1.0))

        st.write(f"Budget Used: {budget_used * 100:.2f}%")

        st.metric("Remaining Budget", f"₹{budget - total_expenses:,}")

    else:

        st.info("Set your monthly budget in Settings.")


# Manual Expense Entry
elif page == "Add Expense":

    st.title("📝 Add Expense")

    if st.session_state.pop("manual_saved", False):

        st.success("Expense saved successfully!")

    with st.form("expense_form", clear_on_submit=True):

        description = st.text_input("Expense Description")

        amount = st.number_input(
            "Amount (₹)",
            min_value=0,
            step=50
        )

        category = st.selectbox(
            "Category",
            [
                "Food",
                "Transportation",
                "Shopping",
                "Rent",
                "Education",
                "Healthcare",
                "Entertainment",
                "Others"
            ]
        )

        expense_date = st.date_input(
            "Date",
            value=date.today()
        )

        submitted = st.form_submit_button("Add Expense")

        if submitted:

            if description.strip() and amount > 0:

                add_expense(
                    description.strip(),
                    amount,
                    category,
                    expense_date
                )

                st.session_state.manual_saved = True

                st.rerun()

            else:

                st.error("Enter a valid description and amount.")


# AI Expense Entry
elif page == "AI Expense Entry":

    st.title("🤖 AI Expense Entry")

    if st.session_state.pop("saved_message", False):

        st.success("AI expenses saved successfully!")

    user_input = st.text_area(
        "Describe your expenses",
        placeholder="I spent 250 on biryani and 500 on petrol."
    )

    if st.button("Extract Expenses with AI"):

        st.session_state.ai_expenses = []

        if user_input.strip():

            try:

                with st.spinner("AI is analyzing your expenses..."):

                    result = extract_expenses(user_input)

                    st.session_state.ai_expenses = result["expenses"]

                if st.session_state.ai_expenses:

                    st.success("Expenses extracted successfully!")

                else:

                    st.warning("No valid expenses found.")

            except Exception:

                st.error("AI extraction failed. Please try again.")

        else:

            st.warning("Please enter your expenses.")

    if st.session_state.ai_expenses:

        st.subheader("AI Extracted Expenses")

        ai_df = pd.DataFrame(st.session_state.ai_expenses)

        st.dataframe(ai_df, use_container_width=True)

        ai_date = st.date_input(
            "Transaction Date",
            value=date.today(),
            key="ai_date"
        )

        if st.button("Confirm and Save Expenses"):

            for item in st.session_state.ai_expenses:

                add_expense(
                    item["description"],
                    item["amount"],
                    item["category"],
                    ai_date
                )

            st.session_state.ai_expenses = []

            st.session_state.saved_message = True

            st.rerun()


# Financial Analytics
elif page == "Financial Analytics":

    st.title("📈 Financial Analytics")

    if not monthly_df.empty:

        col1, col2, col3 = st.columns(3)

        col1.metric("Highest Spending Category", highest_category(monthly_df))

        col2.metric("Average Transaction", f"₹{average_expense(monthly_df):,.2f}")

        col3.metric("Total Transactions", len(monthly_df))

        st.divider()

        chart1, chart2 = st.columns(2)

        with chart1:

            st.plotly_chart(category_chart(monthly_df), use_container_width=True)

        with chart2:

            st.plotly_chart(daily_chart(monthly_df), use_container_width=True)

    else:

        st.info("Add expenses for this month to view analytics.")

    if not df.empty:

        st.plotly_chart(monthly_chart(df), use_container_width=True)


# Monthly Budget Tracker
elif page == "Budget Tracker":

    st.title("🎯 Monthly Budget Tracker")

    if budget > 0:

        budget_used = total_expenses / budget

        remaining_budget = budget - total_expenses

        col1, col2, col3 = st.columns(3)

        col1.metric("Monthly Budget", f"₹{budget:,}")

        col2.metric("Total Expenses", f"₹{total_expenses:,}")

        col3.metric("Remaining Budget", f"₹{remaining_budget:,}")

        st.progress(min(budget_used, 1.0))

        st.write(f"Budget Used: {budget_used * 100:.2f}%")

        if budget_used >= 1:

            st.error("You have reached or exceeded your monthly budget!")

        elif budget_used >= 0.8:

            st.warning("You have used at least 80% of your budget.")

        else:

            st.success("You are within your monthly budget.")

    else:

        st.info("Set a monthly budget in Settings.")


# Transaction History
elif page == "Transaction History":

    st.title("📋 Transaction History")

    tab1, tab2 = st.tabs(
        ["Expense History", "Income and Budget History"]
    )

    with tab1:

        if not df.empty:

            st.dataframe(df, use_container_width=True)

            st.subheader("Delete Expense")

            expense_id = st.selectbox(
                "Select Expense ID",
                df["ID"].tolist()
            )

            if st.button("Delete Expense"):

                delete_expense(int(expense_id))

                st.rerun()

        else:

            st.info("No expenses added yet.")

    with tab2:

        if not history_df.empty:

            st.dataframe(history_df, use_container_width=True)

        else:

            st.info("No financial settings history available.")


# Download Financial Reports
elif page == "Download Reports":

    st.title("📥 Download Financial Reports")

    report_type = st.selectbox(
        "Select Report Type",
        [
            "Current Month Expenses",
            "All-Time Expenses",
            "Income and Budget History"
        ]
    )

    if report_type == "Current Month Expenses":

        report_df = monthly_df.copy()

        file_name = f"expenses_{current_month}.csv"

    elif report_type == "All-Time Expenses":

        report_df = df.copy()

        file_name = "all_expenses.csv"

    else:

        report_df = history_df.copy()

        file_name = "income_budget_history.csv"

    if report_type != "Income and Budget History":

        selected_category = st.selectbox(
            "Filter by Category",
            ["All Categories"] + sorted(report_df["Category"].unique().tolist())
        )

        if selected_category != "All Categories":

            report_df = report_df[
                report_df["Category"] == selected_category
            ]

    if not report_df.empty:

        st.subheader("Report Preview")

        st.dataframe(report_df, use_container_width=True)

        csv_data = report_df.to_csv(index=False).encode("utf-8-sig")

        st.download_button(
            label="Download CSV Report",
            data=csv_data,
            file_name=file_name,
            mime="text/csv"
        )

    else:

        st.info("No records available for the selected report.")


# AI Financial Chatbot
elif page == "AI Assistant":

    st.title("🤖 FinWise AI Assistant")

    st.caption("Ask questions about your spending, savings and monthly budget.")

    st.caption("AI-generated insights may contain errors. This assistant is not a financial advisor.")

    if st.button("Clear Chat History"):

        st.session_state.chat_history = []

        st.rerun()

    financial_context = build_financial_context(
        monthly_df,
        income,
        budget
    )

    for message in st.session_state.chat_history:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

    question = st.chat_input(
        "Ask me about your finances..."
    )

    if question:

        with st.chat_message("user"):

            st.markdown(question)

        with st.chat_message("assistant"):

            try:

                with st.spinner("Analyzing your finances..."):

                    answer = financial_chat(
                        question,
                        financial_context,
                        st.session_state.chat_history
                    )

                st.markdown(answer)

                st.session_state.chat_history.append({
                    "role": "user",
                    "content": question
                })

                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception:

                st.error("Unable to generate a response. Please try again.")


# Monthly Financial Settings
elif page == "Settings":

    st.title("⚙️ Monthly Financial Settings")

    if st.session_state.pop("settings_saved", False):

        st.success("Monthly settings saved successfully!")

    with st.form("monthly_settings_form"):

        new_income = st.number_input(
            "Enter Monthly Income (₹)",
            min_value=0,
            value=income,
            step=500,
            key=f"income_{current_month}"
        )

        new_budget = st.number_input(
            "Set Monthly Budget (₹)",
            min_value=0,
            value=budget,
            step=500,
            key=f"budget_{current_month}"
        )

        save_settings = st.form_submit_button("Save Monthly Settings")

        if save_settings:

            save_monthly_settings(
                current_month,
                new_income,
                new_budget
            )

            st.session_state.settings_saved = True

            st.rerun()