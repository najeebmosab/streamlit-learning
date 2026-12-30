"""Functions shared by all pages."""
import numpy as np
import streamlit as st

# Every key that the pages share, with its first value.
DEFAULTS = {
    "data": None,            # DataFrame loaded on the Home page
    "target": None,          # name of the column to predict
    "feature_names": [],     # numeric columns used as inputs
    "class_names": [],       # class labels as text
    "models": {},            # trained models: name -> object
    "predictions": {},       # test predictions: name -> array
    "accuracies": {},        # test accuracy: name -> number from 0 to 1
    "y_test": None,          # true classes of the test part
    "models_trained": False,
    "history": [],           # saved predictions (used in Task 4)
}


def init_state():
    """Create each key once. Existing values are never replaced."""
    for key, value in DEFAULTS.items():
        if key not in st.session_state:
            # copy lists and dictionaries, so sessions do not share them
            st.session_state[key] = value.copy() if isinstance(value, (list, dict)) else value


def show_sidebar():
    """The same status box on every page."""
    with st.sidebar:
        st.markdown("### Status")
        # ========== TASK 1B: START ==========
        # Write your name in the sidebar. Use: st.write("...")
        st.write("Mosab Najeeb")
        # ========== TASK 1B: END ==========
        s = st.session_state
        st.write("**Data:**", "✅ Ready" if s.data is not None else "❌ Not loaded")
        st.write("**Classes:**", ", ".join(s.class_names) or "None")
        st.write("**Models:**", "✅ Trained" if s.models_trained else "❌ Not trained")


def need_data():
    """Guard: stop the page if no data is loaded."""
    if st.session_state.data is None:
        st.warning("⚠️ No data found. Please go to the **Home** page first.")
        st.stop()


def need_models():
    """Guard: stop the page if no model is trained."""
    if not st.session_state.models_trained:
        st.warning("⚠️ No trained models. Please go to **Train Models** first.")
        st.stop()


class KerasClassifier:
    """Joins a scaler and a Keras network, so it is used like a scikit-learn model."""

    def __init__(self, scaler, network):
        self.scaler = scaler
        self.network = network

    def predict_proba(self, X):
        return self.network.predict(self.scaler.transform(X), verbose=0)

    def predict(self, X):
        return np.argmax(self.predict_proba(X), axis=1)
