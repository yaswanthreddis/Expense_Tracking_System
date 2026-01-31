import streamlit as st
from datetime import datetime
import requests
import pandas as pd


API_URL='http://127.0.0.1:8000'

def analytics_tab():
    col1,col2=st.columns(2)
    with col1:
        start_date=st.date_input("Start Date",datetime(2024,8,1))
    with col2:
        end_date=st.date_input("End Date",datetime(2024,8,5))
    if st.button("Get Analytics"):
        response=requests.get(f"{API_URL}/expenses/summary/",params={"start_date": start_date, "end_date": end_date})
        data = response.json()
        df=pd.DataFrame(data)
        df = df.rename(columns={'category': 'Category', 'amount_pct': 'Percentage'})
        df_sorted=df.sort_values('Percentage',ascending=False)
        st.title("Expense Breakdown By Category")
        st.bar_chart(data=df_sorted.set_index("Category")["Percentage"],width=0,height=0,use_container_width=True)
        st.table(df_sorted)
