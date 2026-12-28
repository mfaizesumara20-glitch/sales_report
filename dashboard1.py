# used streamlit
# How to run this application 
import streamlit as st

# application dashboard title
st.title("Sales Dashboard Application")

# application text display
st.write("welcome to python dashboard")

# display header
st.header("Sales Dashboard Analysis")

# Display information
st.success("Application successfully started")

# display number 
st.metric(
    label="Total Sales", 
    value="100000",
    delta="10%"
)
