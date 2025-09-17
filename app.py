import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score

st.title("Gold Price Prediction App")

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv("gld_price_data.csv")
    return df

df = load_data()

st.subheader("Data Preview")
st.dataframe(df.head())

# Show basic stats
if st.checkbox("Show Data Description"):
    st.write(df.describe())

# Show missing values
if st.checkbox("Show Missing Values"):
    st.write(df.isnull().sum())

# Correlation heatmap
if st.checkbox("Show Correlation Heatmap"):
    df_corr = df.corr()
    fig, ax = plt.subplots(figsize=(10,6))
    sns.heatmap(df_corr, annot=True, fmt=".2f", cmap="coolwarm", ax=ax)
    st.pyplot(fig)

# Prepare features and target
x = df.drop(['Date', 'GLD'], axis=1)
y = df['GLD']

# Train-test split
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

# Model training
model = RandomForestRegressor()
model.fit(x_train, y_train)

# Prediction
y_pred = model.predict(x_test)

# Evaluation
r2 = r2_score(y_test, y_pred)
st.write(f"R2 Score: {r2:.4f}")

# Visualization: Actual vs Predicted
st.subheader("Actual vs Predicted Gold Price")
fig2, ax2 = plt.subplots()
ax2.scatter(y_test, y_pred, color='blue', edgecolor='k')
ax2.set_xlabel('Actual Gold Price')
ax2.set_ylabel('Predicted Gold Price')
ax2.set_title('Actual vs Predicted Gold Price (Random Forest)')
ax2.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--')
st.pyplot(fig2)

# Prediction for user input
st.subheader("Predict Gold Price for Custom Input")
input_data = {}
for col in x.columns:
    input_data[col] = st.number_input(f"Enter {col}", float(x[col].min()), float(x[col].max()), float(x[col].mean()))
input_df = pd.DataFrame([input_data])
if st.button("Predict"):
    pred = model.predict(input_df)[0]
    st.success(f"Predicted Gold Price: {pred:.2f}")