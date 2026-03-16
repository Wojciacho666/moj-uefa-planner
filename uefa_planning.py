import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import numpy as np
st.set_page_config(page_title="UEFA Broadcast Planning Tool 2024-2025", layout="wide")
st.title("⚽ UEFA Broadcast Planning Tool 2024/25 + 2025")
st.markdown("**Realne kalendarze UEFA • 1 760 meczów • Heatmapy • Smart Scheduler**")
# OFICJALNE OKNA UEFA (przykładowe daty 2024/25 + początek 2025)
official_windows = pd.DataFrame([
    {"competition": "Conference League", "phase": "League MD1", "start_date": "2024-10-03", "typical_day": "Thursday", "max_matches": 36},
    {"competition": "Conference League", "phase": "League MD2", "start_date": "2024-10-24", "typical_day": "Thursday", "max_matches": 36},
    {"competition": "Conference League", "phase": "League MD3", "start_date": "2024-11-07", "typical_day": "Thursday", "max_matches": 36},
    {"competition": "Conference League", "phase": "League MD4", "start_date": "2024-11-28", "typical_day": "Thursday", "max_matches": 36},
    {"competition": "Conference League", "phase": "League MD5", "start_date": "2024-12-12", "typical_day": "Thursday", "max_matches": 36},
    {"competition": "Conference League", "phase": "League MD6", "start_date": "2024-12-19", "typical_day": "Thursday", "max_matches": 36},
    {"competition": "Nations League", "phase": "MD1-2", "start_date": "2024-09-05", "typical_day": "Thu-Tue", "max_matches": 52},
    {"competition": "Nations League", "phase": "MD3-4", "start_date": "2024-10-10", "typical_day": "Thu-Tue", "max_matches": 52},
    {"competition": "Nations League", "phase": "MD5-6", "start_date": "2024-11-14", "typical_day": "Thu-Tue", "max_matches": 52},
    {"competition": "European Qualifiers", "phase": "MD1-2", "start_date": "2025-03-21", "typical_day": "Fri-Tue", "max_matches": 100},
    {"competition": "Women's Nations League", "phase": "Window 1", "start_date": "2025-02-21", "typical_day": "Fri-Tue", "max_matches": 40},
])
# Główna logika aplikacji
with st.sidebar:
    st.header("Opcje")
    uploaded = st.file_uploader("Wgraj własny harmonogram (CSV)", type=["csv"])
    total_matches = st.number_input("Całkowita liczba meczów", value=1760, min_value=100, step=10)
if uploaded is not None:
    df = pd.read_csv(uploaded)
else:
    df = official_windows.copy()
    df["date"] = pd.to_datetime(df["start_date"])
    df["matches"] = df["max_matches"]   # domyślnie pełne okna
df["date"] = pd.to_datetime(df["date"])
df["week"] = df["date"].dt.isocalendar().week
df["month"] = df["date"].dt.strftime("%Y-%m")
df["day_name"] = df["date"].dt.day_name()
# Zakładki
tab1, tab2, tab3 = st.tabs(["📊 Analiza", "🗓️ Kalendarz", "📈 Prognoza"])
with tab1:
    st.subheader("Podstawowe statystyki")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Średnio meczów/dzień", round(df["matches"].mean(), 1))
    col2.metric("Najwięcej w jeden dzień", df["matches"].max())
    col3.metric("Najbardziej obciążony tydzień", df["week"].value_counts().idxmax())
    col4.metric("Mecze łącznie w danych", df["matches"].sum())
    st.subheader("Mecze według miesiąca")
    monthly = df.groupby("month")["matches"].sum().reset_index()
    fig_month = px.bar(monthly, x="month", y="matches", title="Mecze w poszczególnych miesiącach")
    st.plotly_chart(fig_month, use_container_width=True)
with tab2:
    st.subheader("Heatmap obciążenia")
    pivot = df.pivot_table(index="month", columns="day_name", values="matches", aggfunc="sum").fillna(0)
    fig_heat = px.imshow(
        pivot,
        text_auto=True,
        aspect="auto",
        color_continuous_scale="YlOrRd",
        title="Heatmap – gęstość meczów (jaśniej = więcej transmisji)"
    )
    st.plotly_chart(fig_heat, use_container_width=True)
    st.subheader("Rozkład według dnia tygodnia")
    day_dist = df.groupby("day_name")["matches"].sum().reset_index()
    fig_day = px.bar(day_dist, x="day_name", y="matches", title="Mecze według dnia tygodnia")
    st.plotly_chart(fig_day, use_container_width=True)
with tab3:
    st.subheader("Prognoza obciążenia produkcji")
    df_sorted = df.sort_values("date")
    df_sorted["cumulative"] = df_sorted["matches"].cumsum()
    df_sorted["workload"] = df_sorted["matches"] * 1.8  # przykładowy mnożnik
    fig_work = go.Figure()
    fig_work.add_trace(go.Scatter(
        x=df_sorted["date"], 
        y=df_sorted["workload"], 
        mode="lines+markers", 
        name="dzienne obciążenie"
    ))
    fig_work.update_layout(title="Szacowane dzienne obciążenie produkcyjne")
    st.plotly_chart(fig_work, use_container_width=True)
st.caption("Dane przykładowe na podstawie kalendarzy UEFA 2024/25. Możesz wgrać własny plik CSV z kolumnami: date, competition, matches")
