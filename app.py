import streamlit as st
import json
import random
import string
from pathlib import Path

# --------------------------
# PAGE CONFIG
# --------------------------
st.set_page_config(page_title="Bank Management System", layout="wide")

# --------------------------
# CSS STYLING (FANCY UI)
# --------------------------
st.markdown("""
<style>
.stButton>button {
    background: linear-gradient(90deg,#00ADB5,#22C55E);
    color:white;
    border-radius:12px;
    height:45px;
    width:100%;
    font-size:18px;
}
</style>
""", unsafe_allow_html=True)

# --------------------------
# DATABASE SETUP
# --------------------------
DATABASE = "data.json"

if Path(DATABASE).exists():
    with open(DATABASE, "r") as f:
        data = json.load(f)
else:
    data = []

def save_data():
    with open(DATABASE, "w") as f:
        json.dump(data, f)

def generate_account():
    digits = random.choices(string.digits, k=4)
    alpha = random.choices(string.ascii_letters, k=4)
    acc = digits + alpha
    random.shuffle(acc)
    return "".join(acc)

# --------------------------
# FANCY HEADER
# --------------------------
st.markdown("""
<h1 style='text-align:center;color:#00ADB5;font-size:48px;'>
🏦 AI Bank Management System
</h1>
""", unsafe_allow_html=True)

# --------------------------
# DASHBOARD METRICS
# --------------------------
col1, col2 = st.columns(2)
col1.metric("Total Users", len(data))
total_balance = sum(user["balance"] for user in data) if data else 0
col2.metric("Total Bank Balance", f"₹ {total_balance}")

# --------------------------
# SIDEBAR MENU
# --------------------------
menu = st.sidebar.selectbox("Select Option", [
    "Create Account",
    "Deposit Money",
    "Withdraw Money",
    "Check Details",
    "Delete Account"
])

# --------------------------
# CREATE ACCOUNT
# --------------------------
if menu == "Create Account":
    st.subheader("Create New Account")

    col1, col2 = st.columns(2)

    with col1:
        name = st.text_input("Enter Name")
        age = st.number_input("Enter Age", min_value=1)

    with col2:
        email = st.text_input("Enter Email")
        mobile = st.text_input("Enter Mobile Number")

    pin = st.text_input("Enter 4 Digit PIN", type="password")

    if st.button("Create Account"):
        if age > 18 and len(pin) == 4 and len(mobile) == 10:
            acc_no = generate_account()

            new_user = {
                "name": name,
                "age": age,
                "email": email,
                "pin": pin,   # store as string
                "Account": acc_no,
                "balance": 0,
                "mobile_no": mobile
            }

            data.append(new_user)
            save_data()

            st.success(f"Account Created! Account No: {acc_no}")
            st.balloons()
        else:
            st.error("Invalid Details!")

# --------------------------
# DEPOSIT MONEY
# --------------------------
elif menu == "Deposit Money":
    st.subheader("Deposit Money")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=1)

    if st.button("Deposit"):
        user = next((i for i in data if i["Account"].strip() == acc.strip() and str(i["pin"]) == str(pin)), None)

        if user:
            if amount <= 10000:
                user["balance"] += amount
                save_data()
                st.success("Amount Credited Successfully")
            else:
                st.error("Maximum Deposit Limit is 10000")
        else:
            st.error("User Not Found")

# --------------------------
# WITHDRAW
# --------------------------
elif menu == "Withdraw Money":
    st.subheader("Withdraw Money")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=1)

    if st.button("Withdraw"):
        user = next((i for i in data if i["Account"].strip() == acc.strip() and str(i["pin"]) == str(pin)), None)

        if user:
            if amount <= user["balance"]:
                user["balance"] -= amount
                save_data()
                st.success("Amount Debited Successfully")
            else:
                st.error("Insufficient Balance")
        else:
            st.error("User Not Found")

# --------------------------
# ACCOUNT DETAILS
# --------------------------
elif menu == "Check Details":
    st.subheader("Account Details")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Check"):
        user = next((i for i in data if i["Account"].strip() == acc.strip() and str(i["pin"]) == str(pin)), None)

        if user:
            st.json(user)
        else:
            st.error("User Not Found")

# --------------------------
# DELETE ACCOUNT
# --------------------------
elif menu == "Delete Account":
    st.subheader("Delete Account")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Delete"):
        user = next((i for i in data if i["Account"].strip() == acc.strip() and str(i["pin"]) == str(pin)), None)

        if user:
            data.remove(user)
            save_data()
            st.success("Account Deleted Successfully")
        else:
            st.error("User Not Found")