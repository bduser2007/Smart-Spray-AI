import streamlit as st 
import utils
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestClassifier
import shap 

# Loading Data
df = utils.mock  # make sure it's a DataFrame, not just a CSV path

# Sidebar and Title
st.markdown("# AI Insights 🤖")
st.sidebar.markdown("# AI Insights 🤖") 

col1, col2 = st.columns([2,3])  #layout

#Adding column to database for Spraying and non-spraying conditions
conditions = (
    (df["Moisture_%"] < 40) &
    (df["Soil_pH"] >= 5) & (df["Soil_pH"] <= 7.5) &
    (df["Nitrogen_ppm"] > 20)
    )

df["Action"] = conditions.map({True: "Spray", False: "Don't Spray"})

# Data Selection
X = df[["Temperature_C", "Soil_pH", "Nitrogen_ppm", "Phosphorus_ppm"]]
y = df["Moisture_%"]
y2 = df["Action"]

# Train/Test Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
X_train, X_test, y2_train, y2_test  = train_test_split(X, y2, test_size=0.2)

# Train Model
model = LinearRegression()
model.fit(X_train, y_train)
model_2 = RandomForestClassifier()
model_2.fit(X_train, y2_train)

# 🚀 User Input + Prediction
with col1: 
    st.subheader("ML Moisture Prediction")

    st.caption("Adjust the sliders to get predictions and suggestions.")

    temp = st.slider("Temperature (°C)", 10, 50, 25)
    ph = st.slider("Soil pH", 3.0, 10.0, 6.5)
    nitrogen = st.slider("Nitrogen (ppm)", 0, 100, 20)
    phosphorus = st.slider("Phosphorus (ppm)", 0, 100, 20)

    input_data = pd.DataFrame({
        "Temperature_C": [temp],
        "Soil_pH": [ph],
        "Nitrogen_ppm": [nitrogen],
        "Phosphorus_ppm": [phosphorus]
    })

    prediction = model.predict(input_data)
    utils.metric_tile("Predicted Soil Moisture", f"{prediction[0]:.2f}%")


with col2:
    st.header("AI Spray Decision System")
    prediction2 = model_2.predict(input_data)

    # 🔍 SHAP-based Explanation
    st.subheader("🔍 Why This Spray Decision?")

    explainer = shap.TreeExplainer(model_2)
    shap_values = explainer.shap_values(input_data)

    # Get feature names and SHAP values for class "Spray"
    features = input_data.columns.tolist()
    if len(shap_values) == 2:
        # Binary classification: access class 1
        shap_scores = shap_values[1][0]
    else:
        # Only one class present (e.g., "Don't Spray")
        shap_scores = shap_values[0][0]

    # Combine and sort by absolute impact
    explanations = sorted(zip(features, shap_scores), key=lambda x: abs(x[1]), reverse=True)
    top_features = explanations[:2]

    # Generate explanation
    reasoning = f"Top factors: {top_features[0][0]} ({top_features[0][1]:+.2f}), {top_features[1][0]} ({top_features[1][1]:+.2f})."

    st.info(f"💡 Reason: {reasoning}")


    utils.metric_tile("Suggested Action:", f" {prediction2[0]}")
    st.caption(f"Accuracy: {model_2.score(X_test, y2_test):.2f}")

    st.header("Stats")

    rcol1, rcol2 = st.columns(2)
    with rcol1:
        average_temp = df["Temperature_C"].mean()
        utils.metric_tile("Average Temperature Across Timeline (C): ", f"{average_temp:.2f}") 

    with rcol2: 
        avg_moisture = df["Moisture_%"].mean()
        utils.metric_tile("Average Moisture Across Timeline (%): ", f"{avg_moisture:.2f}") 

    st.info("We are using Random Forest Classifier, LinearRegression from SKLearn for the predictions. We are using Shap library for the explanations. Accuracy may vary since training data isn't that large.")



    

    







