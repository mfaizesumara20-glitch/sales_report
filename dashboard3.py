
import streamlit as st
import pandas as pd
import statistics
import plotly.express as px

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Expense Management",
    page_icon="💰",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.main {
    background-color: #f5f7fb;
}

[data-testid="stSidebar"] {
    background-color: #17243a;
}

[data-testid="stSidebar"] * {
    color: white;
}

.metric-card {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #e5e7eb;
}

h1 {
    color: #17243a;
    font-weight: 700;
}

</style>
""", unsafe_allow_html=True)


# ---------------- LOAD EXCEL DATA ----------------

@st.cache_data
def load_data():

    df = pd.read_excel(
        "expance analysis.xlsx",
        engine="openpyxl",
        sheet_name="Expanses"
    )

    return df


df = load_data()

# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.title("💰 EXPENSELY")

    st.write("Expense Management System")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Dashboard",
            "Transactions",
            "Analytics"
        ]
    )

    st.divider()

    st.subheader("Filters")

    categories = df["category"].dropna().unique()

    selected_categories = st.multiselect(
        "Select Category",
        categories,
        default=list(categories)
    )

    filtered_df = df[
        df["category"].isin(selected_categories)
    ]

    st.divider()

    st.caption("Expense Management v1.0")


# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    st.title("Expense Dashboard")

    st.write(
        "Welcome! Here's your expense summary."
    )

    st.divider()

    # Calculate statistics

    total_expense = filtered_df["Price"].sum()

    mean_expense = filtered_df["Price"].mean()

    median_expense = filtered_df["Price"].median()

    if not filtered_df.empty:

        mode_expense = statistics.mode(
            filtered_df["Price"]
        )

        std_expense = (
            statistics.stdev(filtered_df["Price"])
            if len(filtered_df) > 1 else 0
        )

    else:
        mode_expense = 0
        std_expense = 0

    # KPI METRICS

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Total Expense",
            f"₹{total_expense:,.2f}"
        )

    with col2:
        st.metric(
            "Average Expense",
            f"₹{mean_expense:,.2f}"
        )

    with col3:
        st.metric(
            "Median Expense",
            f"₹{median_expense:,.2f}"
        )

    with col4:
        st.metric(
            "Transactions",
            len(filtered_df)
        )

    st.divider()

    # CHARTS

    st.subheader("Expense Analysis")

    col1, col2 = st.columns(2)

    with col1:

        pie_fig = px.pie(
            filtered_df,
            names="category",
            values="Price",
            hole=0.5,
            title="Category-wise Expenses"
        )

        st.plotly_chart(
            pie_fig,
            use_container_width=True
        )

    with col2:

        bar_fig = px.bar(
            filtered_df,
            x="category",
            y="Price",
            color="category",
            title="Category-wise Spending",
            text_auto=".2s"
        )

        st.plotly_chart(
            bar_fig,
            use_container_width=True
        )

    st.divider()

    # STATISTICS

    st.subheader("Statistical Analysis")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Mode Expense",
            f"₹{mode_expense:,.2f}"
        )

    with col2:

        st.metric(
            "Standard Deviation",
            f"₹{std_expense:,.2f}"
        )


# ---------------- TRANSACTIONS ----------------

elif page == "Transactions":

    st.title("Expense Transactions")

    st.write(
        "View all your recorded expenses."
    )

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

    csv = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Transactions",
        data=csv,
        file_name="expenses.csv",
        mime="text/csv"
    )


# ---------------- ANALYTICS ----------------

elif page == "Analytics":

    st.title("Expense Analytics")

    st.write(
        "Detailed statistical analysis of your expenses."
    )

    if not filtered_df.empty:

        st.subheader("Expense Statistics")

        st.write("Minimum Expense:", filtered_df["Price"].min())

        st.write("Maximum Expense:", filtered_df["Price"].max())

        st.write("Mean:", filtered_df["Price"].mean())

        st.write("Median:", filtered_df["Price"].median())

        st.write("Mode:", statistics.mode(filtered_df["Price"]))

        if len(filtered_df) > 1:
            st.write(
                "Variance:",
                statistics.variance(filtered_df["Price"])
            )

        st.divider()

        st.subheader("Category Comparison")

        category_data = (
            filtered_df.groupby("category")["Price"]
            .sum()
            .reset_index()
        )

        fig = px.bar(
            category_data,
            x="category",
            y="Price",
            color="Price",
            title="Total Spending by Category"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:

        st.warning("No expense data available.")
