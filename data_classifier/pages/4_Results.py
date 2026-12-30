import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import streamlit as st
from sklearn.metrics import classification_report, confusion_matrix

from utils import init_state, need_models, show_sidebar

st.set_page_config(page_title="Results", page_icon="🏆", layout="wide")
init_state()
show_sidebar()

st.title("🏆 Results")
need_models()

accuracies = st.session_state.accuracies
class_names = st.session_state.class_names
y_test = st.session_state.y_test
best = max(accuracies, key=accuracies.get)

st.header("1. Accuracy of all models")
st.success(f"Best model: **{best}** with {accuracies[best] * 100:.2f}%")
st.bar_chart(pd.DataFrame({"Accuracy (%)": {n: a * 100 for n, a in accuracies.items()}}))

st.header("2. Confusion matrix")
model_name = st.selectbox("Model", list(accuracies))
y_pred = st.session_state.predictions[model_name]
labels = list(range(len(class_names)))

left, right = st.columns(2)
with left:
    fig, ax = plt.subplots(figsize=(5, 4))
    sns.heatmap(confusion_matrix(y_test, y_pred, labels=labels), annot=True, fmt="d", cmap="Greens",
                xticklabels=class_names, yticklabels=class_names, ax=ax)
    ax.set_xlabel("Predicted")
    ax.set_ylabel("True")
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)
with right:
    report = classification_report(y_test, y_pred, labels=labels, target_names=class_names,
                                   output_dict=True, zero_division=0)
    st.dataframe(pd.DataFrame(report).T.round(3), width="stretch")
