import pandas as pd
import streamlit as st
from pathlib import Path

from utils import init_state, show_sidebar

st.set_page_config(page_title="Data Classifier", page_icon="📊", layout="wide")
init_state()

# ========== TASK 1A: START ==========
# Change the title of the app
st.title("📊 Mosab’s Data Classification Lab")
# ========== TASK 1A: END ==========
st.write("Load a table, train several models, predict a new case and compare the results.")

# ── 1. Choose the data ────────────────────────────────────────────────────────
st.header("1. Choose the data")
DATA_DIR = Path(__file__).parent / "data"
source = st.radio("Data source", ["Iris (sample)", "Wine (sample)", "Upload my CSV"], horizontal=True)

df = None
if source == "Upload my CSV":
    uploaded = st.file_uploader("Choose a CSV file", type=["csv"])
    if uploaded is not None:
        df = pd.read_csv(uploaded)
elif source.startswith("Iris"):
    df = pd.read_csv(DATA_DIR / "iris.csv")
else:
    df = pd.read_csv(DATA_DIR / "wine.csv")

# ── 2. Choose the target and save ─────────────────────────────────────────────
if df is not None:
    st.dataframe(df.head(), width="stretch")

    st.header("2. Choose the column to predict")
    target = st.selectbox("Target column", df.columns, index=len(df.columns) - 1)

    if st.button("💾 Save data", type="primary", width="stretch"):
        features = [c for c in df.select_dtypes("number").columns if c != target]
        clean = df[features + [target]].dropna()
        counts = clean[target].astype(str).value_counts()

        if not features:
            st.error("The table needs at least one numeric column besides the target.")
        elif not 2 <= len(counts) <= 20:
            st.error(f"The target needs 2 to 20 classes, but this column has {len(counts)}.")
        elif counts.min() < 10:
            st.error("Each class needs at least 10 rows.")
        else:
            st.session_state.data = clean
            st.session_state.target = target
            st.session_state.feature_names = features
            st.session_state.class_names = sorted(counts.index)
            # Old models belong to the old data, so remove them
            st.session_state.models = {}
            st.session_state.predictions = {}
            st.session_state.accuracies = {}
            st.session_state.y_test = None
            st.session_state.models_trained = False
            st.session_state.history = []
            st.success(f"✅ Saved {len(clean)} rows, {len(features)} features and {len(counts)} classes.")
            st.info("👈 Next page: Explore Data")

show_sidebar()
