import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# --- Page Config ---
st.set_page_config(page_title="AI Model Demand Dashboard by Debayan", page_icon="🧠", layout="wide")
st.title("Max Dashboard: AI Model Demand Over Time")
st.write("Select a year and AI models to see their demand over time. Models not released yet will show a message.")

# --- Years and AI models ---
years = list(range(2000, 2026))
ai_models = ["GPT-1","GPT-2","GPT-3","GPT-3.5","GPT-4","GPT-4o","GPT-5",
             "Gemini 1","Gemini 2","Gemini 2.5 Pro","Claude 1","Claude 2","Claude 3","Claude 3.5","Claude Opus 4","Claude Opus 4.1",
             "Copilot (Codex)","Copilot (GPT-3.5)","Copilot (GPT-4)","Copilot (GPT-5)"]

# --- Generate synthetic demand data ---
np.random.seed(42)
data = {"Year": years}
release_years = {}
for model in ai_models:
    base = np.random.randint(5, 20)
    trend = np.linspace(base, base + np.random.randint(30, 150), len(years))
    seasonal = np.random.randint(-5, 5, len(years))
    # Random release year between 2000 and 2025
    release_year = np.random.randint(2000, 2026)
    release_years[model] = release_year
    trend_mask = np.array([year >= release_year for year in years])
    data[model] = trend * trend_mask + seasonal * trend_mask

df = pd.DataFrame(data)

# --- Sidebar Controls ---
selected_year = st.sidebar.slider(
    "Select Year", min_value=2000, max_value=2025, value=2025, step=1
)

selected_models = st.sidebar.multiselect(
    "Select AI Models to Display",
    options=ai_models,
    default=[ai_models[0]]
)

# --- Filter Data ---
df_filtered = df[df["Year"] <= selected_year]

# Check for models not released yet
models_to_plot = []
for model in selected_models:
    if release_years[model] > selected_year:
        st.warning(f"'{model}' was not made yet in {selected_year}")
    else:
        models_to_plot.append(model)

# --- Line Chart ---
if models_to_plot:
    df_plot = df_filtered[["Year"] + models_to_plot]
    fig = px.line(
        df_plot,
        x="Year",
        y=[col for col in df_plot.columns if col != "Year"],
        labels={"value": "Demand Score", "variable": "AI Model"},
        title=f"AI Model Demand Up to {selected_year}"
    )
    fig.update_layout(xaxis=dict(dtick=1), hovermode="x unified", template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info("No models to display for the selected year.")

# --- Optional Data Table ---
if st.checkbox("Show Raw Data"):
    df_display = df_filtered[["Year"] + [m for m in selected_models if m in models_to_plot]]
    st.dataframe(df_display)
