# used streamlit
# How to run this application 
import streamlit as st
import pandas as pd
import statistics
data = {
    "name": ["Alice", "Bob", "Charlie", "David"],
    "age": [25, 30, 35, 40],
    "department": ["HR", "Finance", "IT", "Marketing"],
    "salary": [50000, 60000, 70000, 80000]
}

df=pd.DataFrame(data)
total_salary = df["salary"].sum()
# application dashboard title
st.title("Employees management dashboard")

# application text display
st.write("Welcome to EMS Analysis Dashboard")

# display header
st.header("Employees Management Dashboard")

# Display information
st.success("Application successfully started")

# display number 
st.metric(
    label="Total Salary", 
    value=f"{total_salary}",
    delta="10%"
)

# Add a divider for all calculations
st.divider()
st.header("Employees Data Analysis")
st.write("Total salary ",df["salary"].sum())
st.write("mean of salary ",df["salary"].mean() )
st.write("median of salary ",df["salary"].median() )
st.write("mean of salary ",df["salary"].mean())
st.write("mean of salary ",statistics.mode(df["salary"]) )
st.write("mean of salary ",statistics.stdev(df["salary"]) )
