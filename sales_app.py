#Task 1 — Build the App

# Displays a title and a short subheader describing the app
# Creates a small hardcoded pandas DataFrame with at least 5 rows and 3 columns: Product, Category, and Sales
# Adds a selectbox that lets the user filter the table by Category
# Displays the filtered DataFrame using st.dataframe()


import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.markdown("<h1 style='text-align: center; color: green;'>Sales Dashboard</h1>", unsafe_allow_html=True)
st.subheader("This is the sales app that shows the sales chart")

sales_df= pd.DataFrame({
    'Product':  ['Laptop', 'Jeans', 'Keyboard', 'Sofa', 'USB', 'Saree','Coffee Table'],
    'Category': ['Electronics', 'Clothing', 'Electronics', 'Furniture', 'Electronics', 'Clothing','Furniture'],
    'Sales':    [35000,25000,15000,48000,5300,15000,50000]
})

st.dataframe(sales_df)

#----------------------------------------------------------------------------------------------------------------

# Task 2 — Add a Sidebar

# Move the selectbox filter into a sidebar using st.sidebar. 
# The main content area should only show the filtered table and a line chart of Sales values for the 
# selected category using st.line_chart().


st.sidebar.title("Filters")
st.sidebar.markdown("---")

category_selected = st.sidebar.selectbox(
   "Select category",
   options=sales_df["Category"].unique().tolist(),
 )

filtered_df = sales_df[sales_df["Category"] == category_selected]


st.write(f"### Showing data for: {category_selected}")
st.dataframe(filtered_df)

st.write("### Sales Trend")
st.line_chart(filtered_df["Sales"])