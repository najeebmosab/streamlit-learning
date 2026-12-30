import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

from utils import init_state, need_data, show_sidebar

st.set_page_config(page_title="Explore Data", page_icon="🔎", layout="wide")
init_state()
show_sidebar()

st.title("🔎 Explore the Data")
need_data()

data = st.session_state.data
target = st.session_state.target
features = st.session_state.feature_names

col1, col2, col3 = st.columns(3)
col1.metric("Rows", len(data))
col2.metric("Features", len(features))
col3.metric("Classes", len(st.session_state.class_names))

st.header("1. Number of rows in each class")
st.bar_chart(data[target].astype(str).value_counts())

st.header("2. Histogram of one feature")
feature = st.selectbox("Feature", features)
fig, ax = plt.subplots(figsize=(8, 3.5))
for name in st.session_state.class_names:
    ax.hist(data.loc[data[target].astype(str) == name, feature], bins=15, alpha=0.6, label=name)
ax.set_xlabel(feature)
ax.set_ylabel("Rows")
ax.legend()
st.pyplot(fig)
plt.close(fig)

# ========== TASK 3: START ==========
# Add a correlation heatmap of the features.
# 1. Write a header with st.header
# 2. Create a figure:       fig, ax = plt.subplots(figsize=(9, 6))
# 3. Draw the heatmap:      sns.heatmap(data[features].corr(), annot=True, ax=ax)
#                           ax.tick_params(axis="y", rotation=0)
# 4. Show it on the page:   st.pyplot(fig)
# ========== TASK 3: END ==========
