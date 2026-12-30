import pandas as pd
import streamlit as st

from utils import init_state, need_models, show_sidebar

st.set_page_config(page_title="Report", page_icon="📄", layout="wide")
init_state()
show_sidebar()

st.title("📄 Final Report")
need_models()

# ========== TASK 5: START ==========
st.metric("Number of rows", len(st.session_state.data))

table = pd.DataFrame({
    "Model": list(st.session_state.accuracies),
    "Accuracy (%)": [
        round(accuracy * 100, 2)
        for accuracy in st.session_state.accuracies.values()
    ],
})

st.dataframe(table, hide_index=True)

st.download_button(
    "Download",
    table.to_csv(index=False),
    "report.csv",
    mime="text/csv",
)
# ========== TASK 5: END ==========
