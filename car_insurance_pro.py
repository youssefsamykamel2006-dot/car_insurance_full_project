
import numpy as np
import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(layout= 'wide', page_title= 'car insurance')

html_title = """<h1 style="color:white;text-align:center;"> Car Insurance Project </h1>"""
st.markdown(html_title, unsafe_allow_html=True)

st.title('Car Insurance Project')

df = pd.read_csv('Cleaned_df.csv', index_col= 0)

st.dataframe(df)

page = st.sidebar.radio('Pages', ['Univariate Analysis','Bivariate Analysis', 'Multivariate Analysis'])

if page == 'Univariate Analysis':

    st.title('Univariate Analysis')

    for col in df.columns:

        st.plotly_chart(px.histogram(data_frame= df, x= col, title= col))
elif page == 'Bivariate Analysis':

    st.title('Bivariate Analysis')

    occu_freq = df.groupby('OCCUPATION')['CLM_FREQ'].sum().sort_values(ascending= False).reset_index()
    st.plotly_chart(px.bar(occu_freq, x= 'OCCUPATION', y= 'CLM_FREQ', title= 'Total number of claims per Profession'))

    car_clm = df.groupby('CAR_TYPE')['OLDCLAIM'].sum().sort_values(ascending= False).reset_index()
    st.plotly_chart(px.bar(car_clm, x= 'CAR_TYPE', y= 'OLDCLAIM', title= 'Total claims Amount per Car Type'))

    st.plotly_chart(px.box(df,x="CLAIM_FLAG",y="AGE",title="Driver Age Distribution by Claim Status"))

    st.plotly_chart(px.histogram(df,x="URBANICITY",color="CLAIM_FLAG",barmode="group",title="Claims by Urban vs Rural"))


elif page == 'Multivariate Analysis' :

    st.title('Multivariate Analysis')

    df_1 = df.groupby(["URBANICITY", "CAR_TYPE"])["CLAIM_FLAG"].count().sort_values(ascending = False).reset_index()
    st.plotly_chart(px.bar(df_1,x="CAR_TYPE",y="CLAIM_FLAG",color="URBANICITY",barmode="group",title="Claim by Car Type and Area"))

    df_2 = df.groupby(["EDUCATION", "OCCUPATION"])["CLAIM_FLAG"].count().sort_values(ascending = False).reset_index()
    st.plotly_chart(px.bar(df_2,x="EDUCATION",y="CLAIM_FLAG",color="OCCUPATION",barmode="group",title="Claim by Education and Job Type"))
