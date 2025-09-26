import pandas as pd 
import streamlit as st
import utils
import copy
import seaborn as sns
import matplotlib.pyplot as plt
import altair as alt


st.markdown("# Live Data 📊")
st.sidebar.markdown("# Live Data 📊 ")

df = copy.deepcopy(utils.mock)

df = df.drop(df.index[86:100])

col1, col2 = st.columns([1,2])

with col1:
    st.subheader("Soil Type vs Moisture Levels")
    
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.boxplot(x='Soil_Type', y='Moisture_%', data=df, ax=ax)
    ax.set_title('Soil Type vs Moisture Levels')
    ax.set_xlabel('Soil Type')
    ax.set_ylabel('Moisture (%)')
    ax.tick_params(axis='x', rotation=45)
    ax.grid(True, linestyle='--', alpha=0.5)
    
    st.pyplot(fig)


    st.subheader("Moisture Over Time - Dhaka")
    
    dhaka_df = df[df['Location'] == 'Dhaka'].sort_values('Timestamp')
    
    line_chart = alt.Chart(dhaka_df).mark_line(point=True).encode(
        x='Timestamp:T',
        y='Moisture_%:Q',
        tooltip=['Timestamp:T', 'Moisture_%:Q']
    ).properties(
        width=600,
        height=300
    )
    
    st.altair_chart(line_chart, use_container_width=True)

    st.subheader("Nutrient Correlation Heatmap")

    nutrient_cols = ['Nitrogen_ppm', 'Phosphorus_ppm', 'Potassium_ppm']
    corr = df[nutrient_cols].corr()

    fig2, ax2 = plt.subplots(figsize=(6, 4))
    sns.heatmap(corr, annot=True, cmap='coolwarm', center=0, ax=ax2)
    ax2.set_title('Correlation Between Nutrients')
    
    st.pyplot(fig2)

 


with col2:
    st.subheader("Latest Readings")
    st.dataframe(df.tail(15))
    st.subheader("All Data")
    st.dataframe(df)




