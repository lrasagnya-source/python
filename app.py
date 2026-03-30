import streamlit as st
st.set_page_config(page_title="Expense Tracker", page_icon=":moneybag:", layout="wide")
st.title(" Expense Tracker App")
if "expenses" not in st.session_state:
    st.session_state.expenses = []
col1, col2  = st.columns(2)

with col1:    
     st.header("Add expense")
     with st.form("expense_form"):
         Expense_title = st.text_input("Expense Title")
         Expense_amount = st.number_input("Expense Amount", min_value=0)
         category = st.selectbox("Select category",["Food", "Transport", "Entertainment", "Other"])
         add = st.form_submit_button("Add Expense")
         if add:
                st.session_state.expenses.append({"title": Expense_title, "amount": Expense_amount, "category": category})
                st.success("Expense added successfully!")
with col2:
    st.subheader("Expense Summary")
    st.write(f"Total Expenses:" ,Expense_amount)
    total_expenses = sum(expense["amount"] for expense in st.session_state.expenses)
    show_details = st.toggle("Show Details")
    if show_details:
         for item in st.session_state.expenses:
             st.write(f"{item['title']} - {item['amount']:.2f} ({item['category']})")
             category = st.selectbox("Filter by category",["All", "Food", "Transport", "Entertainment", "Other"])
         if category != "All":
            filtered_expenses = [expense for expense in st.session_state.expenses if expense["category"] == category]
         for item in filtered_expenses:
            st.write(f"{item['title']} - {item['amount']:.2f} ({item['category']})")
    else:
        st.warning("No expenses added")
              
