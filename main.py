import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="DashVacina", layout='wide')

df = pd.read_csv('vacinacao_corrigido.csv')

st.title("DashVacina: Vacinação 2021-2022")

df['date'] = pd.to_datetime(df['date'])

colunas_numericas = ['total_vaccinations','people_fully_vaccinated','daily_vaccinations' ]
for atributo in colunas_numericas:
  df[atributo] = pd.to_numeric(df[atributo], errors='coerce')
eh_nulo = df[['total_vaccinations', 'people_fully_vaccinated', 'daily_vaccinations']]
df = df.fillna(0)

fig1 = px.line(df, x='date', y= 'total_vaccinations', color = 'location',
               title = 'Vacinação 2020-2021 por data e país')
fig1.update_layout(xaxis_title= 'Data', yaxis_title = 'Total de Vacinação')
fig1.show()

df_brie = df.query('location == "Brazil" or location == "India" or location == "United States"')
fig2 = px.pie(df_brie, values = 'people_fully_vaccinated', names = 'location',
              title = 'Comparativo de Vacinação Brasil, India e EUA')
fig2.show()

df_filtro = df.query('location == "ASIA" or location == "CHINA"')
fig3 = px.histogram(df_filtro, x='date', y='daily_vaccinations')
fig3.show()

st.plotly_chart(fig1, use_container_width=True)
st.plotly_chart(fig2, use_container_width=True)
st.plotly_chart(fig3, use_container_width=True)
