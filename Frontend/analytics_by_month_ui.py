import streamlit as st
from datetime import datetime
import requests
import pandas as pd


API_URL='http://127.0.0.1:8000'

def analytics_by_month_tab():
    response=requests.get(f"{API_URL}/expenses/summary/by-month")
    data = response.json()
    df=pd.DataFrame(data)
    df = df.rename(columns={'Month_Name': 'Month Name'})
    df_sorted=df.sort_values('Month_no')
    df_sorted_tb = df.sort_values('Month_no').set_index("Month_no")[['Month Name', 'Total']]
    df_sorted_tb.index.name = None   # removes "Month_no" header

    st.title("Expense Breakdown By Month")
    st.bar_chart(data=df_sorted.set_index("Month Name")["Total"],width=0,height=0,use_container_width=True)
    st.table(df_sorted_tb)