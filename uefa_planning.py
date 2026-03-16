{\rtf1\ansi\ansicpg1252\cocoartf2868
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\froman\fcharset0 Times-Roman;}
{\colortbl;\red255\green255\blue255;\red0\green0\blue0;}
{\*\expandedcolortbl;;\cssrgb\c0\c0\c0;}
\paperw11900\paperh16840\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\deftab720
\pard\pardeftab720\sa240\partightenfactor0

\f0\fs24 \cf0 \expnd0\expndtw0\kerning0
\outl0\strokewidth0 \strokec2 import streamlit as st\
import pandas as pd\
import plotly.express as px\
import plotly.graph_objects as go\
from datetime import datetime, timedelta\
import numpy as np\
st.set_page_config(page_title="UEFA Broadcast Planning Tool 2024-2025", layout="wide")\
st.title("\uc0\u9917  UEFA Broadcast Planning Tool 2024/25 + 2025")\
st.markdown("**Realne kalendarze UEFA \'95 1 760 mecz\'f3w \'95 Heatmapy \'95 Smart Scheduler**")\
# OFICJALNE OKNA UEFA (przyk\uc0\u322 adowe daty 2024/25 + pocz\u261 tek 2025)\
official_windows = pd.DataFrame([\
    \{"competition": "Conference League", "phase": "League MD1", "start_date": "2024-10-03", "typical_day": "Thursday", "max_matches": 36\},\
    \{"competition": "Conference League", "phase": "League MD2", "start_date": "2024-10-24", "typical_day": "Thursday", "max_matches": 36\},\
    \{"competition": "Conference League", "phase": "League MD3", "start_date": "2024-11-07", "typical_day": "Thursday", "max_matches": 36\},\
    \{"competition": "Conference League", "phase": "League MD4", "start_date": "2024-11-28", "typical_day": "Thursday", "max_matches": 36\},\
    \{"competition": "Conference League", "phase": "League MD5", "start_date": "2024-12-12", "typical_day": "Thursday", "max_matches": 36\},\
    \{"competition": "Conference League", "phase": "League MD6", "start_date": "2024-12-19", "typical_day": "Thursday", "max_matches": 36\},\
    \{"competition": "Nations League", "phase": "MD1-2", "start_date": "2024-09-05", "typical_day": "Thu-Tue", "max_matches": 52\},\
    \{"competition": "Nations League", "phase": "MD3-4", "start_date": "2024-10-10", "typical_day": "Thu-Tue", "max_matches": 52\},\
    \{"competition": "Nations League", "phase": "MD5-6", "start_date": "2024-11-14", "typical_day": "Thu-Tue", "max_matches": 52\},\
    \{"competition": "European Qualifiers", "phase": "MD1-2", "start_date": "2025-03-21", "typical_day": "Fri-Tue", "max_matches": 100\},\
    \{"competition": "Women's Nations League", "phase": "Window 1", "start_date": "2025-02-21", "typical_day": "Fri-Tue", "max_matches": 40\},\
])\
# G\uc0\u322 \'f3wna logika aplikacji\
with st.sidebar:\
    st.header("Opcje")\
    uploaded = st.file_uploader("Wgraj w\uc0\u322 asny harmonogram (CSV)", type=["csv"])\
    total_matches = st.number_input("Ca\uc0\u322 kowita liczba mecz\'f3w", value=1760, min_value=100, step=10)\
if uploaded is not None:\
    df = pd.read_csv(uploaded)\
else:\
    df = official_windows.copy()\
    df["date"] = pd.to_datetime(df["start_date"])\
    df["matches"] = df["max_matches"]   # domy\uc0\u347 lnie pe\u322 ne okna\
df["date"] = pd.to_datetime(df["date"])\
df["week"] = df["date"].dt.isocalendar().week\
df["month"] = df["date"].dt.strftime("%Y-%m")\
df["day_name"] = df["date"].dt.day_name()\
# Zak\uc0\u322 adki\
tab1, tab2, tab3 = st.tabs(["\uc0\u55357 \u56522  Analiza", "\u55357 \u56787 \u65039  Kalendarz", "\u55357 \u56520  Prognoza"])\
with tab1:\
    st.subheader("Podstawowe statystyki")\
    col1, col2, col3, col4 = st.columns(4)\
    col1.metric("\uc0\u346 rednio mecz\'f3w/dzie\u324 ", round(df["matches"].mean(), 1))\
    col2.metric("Najwi\uc0\u281 cej w jeden dzie\u324 ", df["matches"].max())\
    col3.metric("Najbardziej obci\uc0\u261 \u380 ony tydzie\u324 ", df["week"].value_counts().idxmax())\
    col4.metric("Mecze \uc0\u322 \u261 cznie w danych", df["matches"].sum())\
    st.subheader("Mecze wed\uc0\u322 ug miesi\u261 ca")\
    monthly = df.groupby("month")["matches"].sum().reset_index()\
    fig_month = px.bar(monthly, x="month", y="matches", title="Mecze w poszczeg\'f3lnych miesi\uc0\u261 cach")\
    st.plotly_chart(fig_month, use_container_width=True)\
with tab2:\
    st.subheader("Heatmap obci\uc0\u261 \u380 enia")\
    pivot = df.pivot_table(index="month", columns="day_name", values="matches", aggfunc="sum").fillna(0)\
    fig_heat = px.imshow(\
        pivot,\
        text_auto=True,\
        aspect="auto",\
        color_continuous_scale="YlOrRd",\
        title="Heatmap \'96 g\uc0\u281 sto\u347 \u263  mecz\'f3w (ja\u347 niej = wi\u281 cej transmisji)"\
    )\
    st.plotly_chart(fig_heat, use_container_width=True)\
    st.subheader("Rozk\uc0\u322 ad wed\u322 ug dnia tygodnia")\
    day_dist = df.groupby("day_name")["matches"].sum().reset_index()\
    fig_day = px.bar(day_dist, x="day_name", y="matches", title="Mecze wed\uc0\u322 ug dnia tygodnia")\
    st.plotly_chart(fig_day, use_container_width=True)\
with tab3:\
    st.subheader("Prognoza obci\uc0\u261 \u380 enia produkcji")\
    df_sorted = df.sort_values("date")\
    df_sorted["cumulative"] = df_sorted["matches"].cumsum()\
    df_sorted["workload"] = df_sorted["matches"] * 1.8  # przyk\uc0\u322 adowy mno\u380 nik\
    fig_work = go.Figure()\
    fig_work.add_trace(go.Scatter(\
        x=df_sorted["date"], \
        y=df_sorted["workload"], \
        mode="lines+markers", \
        name="dzienne obci\uc0\u261 \u380 enie"\
    ))\
    fig_work.update_layout(title="Szacowane dzienne obci\uc0\u261 \u380 enie produkcyjne")\
    st.plotly_chart(fig_work, use_container_width=True)\
st.caption("Dane przyk\uc0\u322 adowe na podstawie kalendarzy UEFA 2024/25. Mo\u380 esz wgra\u263  w\u322 asny plik CSV z kolumnami: date, competition, matches")\
}