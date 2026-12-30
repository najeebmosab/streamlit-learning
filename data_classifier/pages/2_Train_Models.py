import pandas as pd
import streamlit as st

from utils import KerasClassifier, init_state, need_data, show_sidebar

st.set_page_config(page_title="Train Models", page_icon="🏋️", layout="wide")
init_state()

st.title("🏋️ Train the Models")
if st.session_state.data is None:
    show_sidebar()
need_data()

# ── Settings ──────────────────────────────────────────────────────────────────
st.header("1. Settings")
col1, col2, col3 = st.columns(3)
test_size = col1.slider("Test part (%)", 10, 40, 20, step=5)
k = col2.slider("K for KNN", 1, 15, 5)
epochs = col3.slider("Epochs for ANN", 10, 100, 40, step=10)

# ── Training ──────────────────────────────────────────────────────────────────
st.header("2. Training")
if st.button("🚀 Start training", type="primary", width="stretch"):
    # ========== TASK 2A: START ==========
    from sklearn.ensemble import RandomForestClassifier
    # ========== TASK 2A: END ==========
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import accuracy_score
    from sklearn.model_selection import train_test_split
    from sklearn.neighbors import KNeighborsClassifier
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    from sklearn.tree import DecisionTreeClassifier

    class_names = st.session_state.class_names
    X = st.session_state.data[st.session_state.feature_names].to_numpy(dtype="float32")
    # change each class label into its number in class_names
    y = st.session_state.data[st.session_state.target].astype(str).map(class_names.index).to_numpy()
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size / 100, stratify=y, random_state=42
    )

    models, predictions, accuracies = {}, {}, {}

    # Classical models
    classical = {
        "Logistic Regression": make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)),
        "KNN": make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=k)),
        "Decision Tree": DecisionTreeClassifier(max_depth=4, random_state=42),
        # ========== TASK 2B: START ==========
        # Add one line: "Random Forest": RandomForestClassifier(random_state=42),
        "Random Forest": RandomForestClassifier(random_state=42),
        # ========== TASK 2B: END ==========
    }
    for name, model in classical.items():
        with st.spinner(f"Training {name}..."):
            model.fit(X_train, y_train)
        models[name] = model

    # Neural network
    with st.spinner("Training ANN..."):
        import tensorflow as tf

        tf.keras.utils.set_random_seed(42)
        scaler = StandardScaler().fit(X_train)
        network = tf.keras.Sequential([
            tf.keras.layers.Input(shape=(X.shape[1],)),
            tf.keras.layers.Dense(32, activation="relu"),
            tf.keras.layers.Dense(16, activation="relu"),
            tf.keras.layers.Dense(len(class_names), activation="softmax"),
        ])
        network.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
        network.fit(scaler.transform(X_train), y_train, epochs=epochs, batch_size=16, verbose=0)
        models["ANN"] = KerasClassifier(scaler, network)

    # Test every model in the same way
    for name, model in models.items():
        predictions[name] = model.predict(X_test)
        accuracies[name] = accuracy_score(y_test, predictions[name])

    # Save the results for the other pages
    st.session_state.models = models
    st.session_state.predictions = predictions
    st.session_state.accuracies = accuracies
    st.session_state.y_test = y_test
    st.session_state.models_trained = True
    st.session_state.history = []  # old predictions came from old models

if st.session_state.models_trained:
    st.success("✅ Training finished.")
    table = pd.DataFrame({
        "Model": list(st.session_state.accuracies),
        "Test accuracy (%)": [round(a * 100, 2) for a in st.session_state.accuracies.values()],
    })
    st.dataframe(table, width="stretch", hide_index=True)

show_sidebar()
