import pandas as pd
import streamlit as st
import plotly.express as px

df = pd.read_csv("hakata_yakiniku_cleaned.csv")

st.title("博多 焼肉サーチ")

price_limit = st.slider("ディナー価格の上限", min_value=2000, max_value=15000, step=500, value=8000)
score_limit = st.slider("人気スコアの下限", min_value=0.0, max_value=20.0, step=1.0, value=5.0)

filtered_df = df[
    (df['dinner_price_max'] <= price_limit) &
    (df['pop_score'] >= score_limit)
]

st.write(f"該当件数: {len(filtered_df)}件")

fig = px.scatter(
    filtered_df,
    x='pop_score',
    y='dinner_price_max',
    hover_data=['name', 'station', 'rating', 'review_count'],
    title='人気スコアとディナー価格帯の散布図'
)
st.plotly_chart(fig)

st.subheader("コスパが良い店 上位10件")
top10 = filtered_df.sort_values('cospa_score', ascending=False).head(10)
st.dataframe(top10[['name', 'station', 'rating', 'review_count', 'dinner_price_max', 'cospa_score']])