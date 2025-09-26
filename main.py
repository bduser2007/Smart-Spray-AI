import streamlit as st 

# Define the pages (no need for ./ or pages/)
page_1 = st.Page("1_Dashboard.py", title="Dashboard", icon="🛖")
page_2 = st.Page("2_Live_Data.py", title="Live Data", icon="📊")
page_3 = st.Page("3_AI_Insights.py", title="AI Insights", icon="🤖")
page_4 = st.Page("4_Controls.py", title = "Controls", icon = "⚙️")

pg = st.navigation([page_1, page_3, page_2, page_4], position = "top")
pg.run()
