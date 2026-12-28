
import streamlit as st
import pandas as pd
import statistics
import openpyxl
import plotly.express as px

# Read Excel
data = pd.read_excel(
    "expance analysis.xlsx",
    engine="openpyxl",
    sheet_name="Expanses"
)

df = pd.DataFrame(data)

total_expance = df["Price"].sum()

# Dashboard title
st.title("Expense Management Dashboard")
st.write("Welcome to Expense Analysis Dashboard")

st.header("Expense Management Dashboard")
st.success("Application successfully started",)

# Expense Analysis Metrics
col1, col2, col3, col4 = st.columns(4)

with col1:
    with st.container(border=True):
        st.metric("Mean Expense",df['Price'].mean())

with col2:
    with st.container(border=True):
        st.metric("Median Expense",df['Price'].median())

with col3:
    with st.container(border=True):
        st.metric("Mode Expense",statistics.mode(df['Price']))

with col4:
    with st.container(border=True):
        st.metric("Standard Deviation", f"{statistics.stdev(df['Price']):.2f}")

# Total expense
st.metric(
    label="Total Expense",
    value=f"{total_expance}"
)

st.divider()

# Expense analysis
st.header("Expense Data Analysis")


st.write("Total Expense:", df["Price"].sum())
st.write("Mean Expense:", df["Price"].mean())
st.write("Median Expense:", df["Price"].median())
st.write("Mode Expense:", statistics.mode(df["Price"]))
st.write("Standard Deviation:", statistics.stdev(df["Price"]))

# Display data table
st.divider()
st.header("Expense Analysis Table")

st.dataframe(df)

# Pie chart
st.divider()
st.subheader("Expense Share")

pie_fig = px.pie(
    df,
    names="category",
    values="Price",
    hole=0.4,
    title="Category-wise Expense Distribution"
)

st.plotly_chart(pie_fig, use_container_width=False)
