import numpy as np
import pandas as pd
import streamlit as st

from utils import init_state, need_data, need_models, show_sidebar

st.set_page_config(page_title="Predict", page_icon="🔮", layout="wide")
init_state()
show_sidebar()

st.title("🔮 Predict a New Case")
need_data()
need_models()

data = st.session_state.data
features = st.session_state.feature_names
class_names = st.session_state.class_names

st.header("1. Enter the values")
values = []
columns = st.columns(4)
for i, name in enumerate(features):
    with columns[i % 4]:
        values.append(st.number_input(name, value=float(data[name].mean())))

st.header("2. Choose a model")
model_name = st.selectbox("Model", list(st.session_state.models))

if st.button("🔮 Predict", type="primary", width="stretch"):
    model = st.session_state.models[model_name]
    probabilities = model.predict_proba(np.array([values], dtype="float32"))[0]
    best = int(np.argmax(probabilities))
    confidence = float(probabilities[best]) * 100

    message = f"**{class_names[best]}** with {confidence:.1f}% confidence ({model_name})"
    if confidence >= 70:
        st.success(message)
    elif confidence >= 40:
        st.warning(message)
    else:
        st.error(message)

    st.bar_chart(pd.DataFrame({"Probability (%)": probabilities * 100}, index=class_names))

    # ========== TASK 4A: START ==========
    # Add this prediction to the history list.
    # The list is ready: st.session_state.history
    # Use .append() with a dictionary: "Model", "Prediction", "Confidence (%)"
    # The values are in: model_name, class_names[best], confidence
     st.session_state.history.append({
        "Model": model_name,
        "Prediction": class_names[best],
        "Confidence (%)": confidence,
        })
    # ========== TASK 4A: END ==========

# ========== TASK 4B: START ==========
st.header("Prediction history")

history_table = pd.DataFrame(
    st.session_state.history,
    columns=["Model", "Prediction", "Confidence (%)"]
)
st.dataframe(history_table, hide_index=True)

if st.button("Clear history"):
    st.session_state.history = []
    st.rerun()
# ========== TASK 4B: END ==========
