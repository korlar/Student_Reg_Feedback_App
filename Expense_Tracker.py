import streamlit as st
import pandas as pd

st.set_page_config(page_title="Expense Tracker", layout="centered")

# Initialize session state
if "expenses" not in st.session_state:
    st.session_state.expenses = []
if "monthly_budget" not in st.session_state:
    st.session_state.monthly_budget = None

st.title("💸 Expense Tracker")

# Budget section
st.subheader("Set Monthly Budget")
budget = st.number_input("Monthly Budget (₦)", min_value=0.0, step=100.0, format="%.2f")
if st.button("Save Budget"):
    st.session_state.monthly_budget = budget
    st.success(f"Monthly budget set to ₦{budget:,.2f}")

# Add expense
st.subheader("Add Expense")
category = st.text_input("Category")
amount = st.number_input("Amount (₦)", min_value=0.0, step=10.0, format="%.2f")
if st.button("Add Expense"):
    if category and amount > 0:
        st.session_state.expenses.append({"category": category, "amount": amount})
        st.success(f"Added {category} → ₦{amount:,.2f}")
    else:
        st.warning("Please enter a valid category and amount.")

# Display expenses
st.subheader("All Expenses")
if st.session_state.expenses:
    df = pd.DataFrame(st.session_state.expenses)

    # Format table with ₦ and 2 decimals
    df_display = df.copy()
    df_display["amount"] = df_display["amount"].map(lambda x: f"₦{x:,.2f}")
    st.table(df_display)

    # Total spent
    total_spent = df["amount"].sum()
    st.metric("Total Spent", f"₦{total_spent:,.2f}")

    # Compare with budget
    if st.session_state.monthly_budget:
        remaining = st.session_state.monthly_budget - total_spent
        st.metric("Remaining Budget", f"₦{remaining:,.2f}")

    # Highest spending category
    category_totals = df.groupby("category")["amount"].sum()
    highest_category = category_totals.idxmax()
    highest_amount = category_totals.max()
    st.metric("Highest Spending Category", f"{highest_category} → ₦{highest_amount:,.2f}")

    if remaining < 0:
        st.error("⚠️ Warning: You have exceeded your budget!")
        

else:
    st.info("No expenses added yet.")

# Goodbye footer only if tracker used
if st.session_state.expenses and st.session_state.monthly_budget:
    st.markdown("---")
    st.markdown("👋 **Goodbye! Thanks for using Expense Tracker**")