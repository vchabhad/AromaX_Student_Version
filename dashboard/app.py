import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(page_title="AromaX Executive Dashboard", layout="wide")

st.title("AromaX Executive Dashboard")
st.markdown("### Q2 Business Performance Review")

# Data Loading
@st.cache_data
def load_data():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    base_path = os.path.join(current_dir, "..", "datasets")
    if not os.path.exists(base_path):
        st.error(f"Datasets not found at {base_path}. Please run the generator first.")
        return None, None, None
    
    df_customers = pd.read_csv(f"{base_path}/customers.csv")
    df_products = pd.read_csv(f"{base_path}/products.csv")
    df_orders = pd.read_csv(f"{base_path}/orders.csv")
    
    # Merge for analysis
    df_merged = df_orders.merge(df_products, on='product_id').merge(df_customers, on='customer_id')
    
    # Calculate revenue and cost
    df_merged['revenue'] = df_merged['quantity'] * df_merged['selling_price'] * (1 - df_merged['discount_applied'])
    df_merged['cost'] = df_merged['quantity'] * df_merged['cost_price']
    df_merged['profit'] = df_merged['revenue'] - df_merged['cost']
    
    return df_customers, df_products, df_merged

df_customers, df_products, df_merged = load_data()

if df_merged is not None:
    # Sidebar filters
    st.sidebar.header("Filters")
    categories = ["All"] + df_products['category'].unique().tolist()
    category_filter = st.sidebar.selectbox("Select Category", categories)

    if category_filter != "All":
        df_filtered = df_merged[df_merged['category'] == category_filter]
    else:
        df_filtered = df_merged

    # Metrics
    total_revenue = df_filtered['revenue'].sum()
    total_profit = df_filtered['profit'].sum()
    gross_margin = (total_profit / total_revenue) * 100 if total_revenue > 0 else 0

    # KPI Row
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Revenue", f"₹{total_revenue:,.2f}")
    col2.metric("Total Profit", f"₹{total_profit:,.2f}")
    col3.metric("Gross Profit Margin", f"{gross_margin:.1f}%")

    if gross_margin < 20:
        st.warning(f"⚠️ **Alert**: Margin is below the 20% threshold! Check discounting logic.")

    st.markdown("---")
    
    # Charts
    colA, colB = st.columns(2)
    
    with colA:
        st.markdown("### Revenue vs Profit by Category")
        category_agg = df_merged.groupby('category')[['revenue', 'profit']].sum().reset_index()
        fig_bar = px.bar(category_agg, x='category', y=['revenue', 'profit'], barmode='group',
                         title="Revenue and Profit comparison")
        st.plotly_chart(fig_bar, use_container_width=True)
        
    with colB:
        st.markdown("### Discounts Applied Over Time")
        time_agg = df_merged.groupby(df_merged['order_date'].str[:10])['discount_applied'].mean().reset_index()
        fig_line = px.line(time_agg, x='order_date', y='discount_applied', title="Average Discount % per Day")
        st.plotly_chart(fig_line, use_container_width=True)
