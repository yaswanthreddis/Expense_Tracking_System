import streamlit as st
from add_update_ui import addupdate_tab
from analytics_ui import analytics_tab
from analytics_by_month_ui import analytics_by_month_tab
from datetime import datetime
import requests

st.title("Expense Management System")
API_URL='http://127.0.0.1:8000'
tab1,tab2,tab3=st.tabs(['Add/Update','Analytics By Category','Analytics By Month'])
with tab1:
    addupdate_tab()
with tab2:
    analytics_tab()
with tab3:
    analytics_by_month_tab()