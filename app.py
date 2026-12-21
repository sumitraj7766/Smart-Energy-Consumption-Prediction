
import streamlit as st
import pandas as pd
import numpy as np
import joblib
import json

# -----------------------------
# PAGE CONFIGURATION
# -----------------------------

st.set_page_config(
    page_title="Smart Energy Predictor",
    page_icon="⚡",
    layout="wide"
)

# -----------------------------
# LOAD MODEL AND PROFILE
# -----------------------------

@st.cache_resource
def load_model():
    return joblib.load("energy_consumption_model (1).pkl")

@st.cache_data
def load_profile():
    with open("training_profile.json", "r") as f:
        return json.load(f)

model = load_model()
profile = load_profile()

# -----------------------------
# HEADER
# -----------------------------

st.title("⚡ Smart Energy Consumption Predictor")

st.markdown(
    "### Machine Learning Based Energy Prediction System"
)

st.write(
    "Enter building and environmental information "
    "to estimate energy consumption."
)

st.divider()

# -----------------------------
# INPUT FORM
# -----------------------------

with st.form("prediction_form"):

    st.subheader("Building Information")

    col1, col2 = st.columns(2)

    inputs = {}

    with col1:
        st.markdown("#### Environmental Information")

        for feature in [
            "Temperature",
            "Humidity"
        ]:
            if feature in profile["numeric"]:
                stats = profile["numeric"][feature]

                inputs[feature] = st.number_input(
                    feature,
                    value=float(stats["median"]),
                    help=f"Training range: {stats['min']} to {stats['max']}"
                )

        st.markdown("#### Building Information")

        for feature in [
            "SquareFootage",
            "Occupancy"
        ]:
            if feature in profile["numeric"]:
                stats = profile["numeric"][feature]

                inputs[feature] = st.number_input(
                    feature,
                    value=float(stats["median"]),
                    help=f"Training range: {stats['min']} to {stats['max']}"
                )

    with col2:
        st.markdown("#### Energy Usage")

        for feature in [
            "RenewableEnergy"
        ]:
            if feature in profile["numeric"]:
                stats = profile["numeric"][feature]

                inputs[feature] = st.number_input(
                    feature,
                    value=float(stats["median"])
                )

        st.markdown("#### Usage Categories")

        for feature in [
            "HVACUsage",
            "LightingUsage",
            "DayOfWeek",
            "Holiday"
        ]:
            if feature in profile["categorical"]:
                options = profile["categorical"][feature]

                inputs[feature] = st.selectbox(
                    feature,
                    options=options
                )

    st.markdown("#### Time Information")

    time_col1, time_col2 = st.columns(2)

    with time_col1:
        selected_hour = st.slider(
            "Hour of Day",
            min_value=0,
            max_value=23,
            value=12
        )

    with time_col2:
        selected_month = st.selectbox(
            "Month",
            options=list(range(1, 13)),
            index=0
        )

    inputs["Hour_sin"] = np.sin(
        2 * np.pi * selected_hour / 24
    )

    inputs["Hour_cos"] = np.cos(
        2 * np.pi * selected_hour / 24
    )

    inputs["Month_sin"] = np.sin(
        2 * np.pi * selected_month / 12
    )

    inputs["Month_cos"] = np.cos(
        2 * np.pi * selected_month / 12
    )

    predict_button = st.form_submit_button(
        "⚡ Predict Energy Consumption",
        use_container_width=True
    )

# -----------------------------
# PREDICTION
# -----------------------------

if predict_button:

    try:
        input_df = pd.DataFrame(
            [inputs]
        ).reindex(
            columns=profile["feature_columns"]
        )

        prediction = model.predict(input_df)[0]

        st.divider()
        st.subheader("Prediction Result")

        if prediction < 0:
            st.warning(
                "The model produced a negative prediction. "
                "Please review the input values and model."
            )
        else:
            st.metric(
                label="Predicted Energy Consumption",
                value=f"{prediction:.2f} kWh"
            )

            st.success(
                "Energy consumption prediction completed!"
            )

        with st.expander("View submitted input data"):
            st.dataframe(input_df, use_container_width=True)

    except Exception as error:
        st.error(f"Prediction failed: {error}")

# -----------------------------
# FOOTER
# -----------------------------

st.divider()

st.caption(
    "Smart Energy Consumption Prediction | "
    "Machine Learning Project"
)
