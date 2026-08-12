import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv('vehicles_us.csv')

st.header('Explorador de vehículos')

hist_button = st.button('Construir histograma')

if hist_button:
    st.write('Creación de un histograma para el conjunto de datos')
    fig = px.histogram(df, x='odometer')
    st.plotly_chart(fig, width='stretch')

scatter_button = st.button('Construir gráfico de dispersión')

if scatter_button:
        st.write('Creación de un gráfico de dispersión')
        fig = px.scatter(df, x='odometer', y='price')
        st.plotly_chart(fig, width='stretch')