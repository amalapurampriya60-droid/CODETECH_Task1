# SALES TREND VISUALIZATION + SALES PREDICTION DASHBOARD

# Install Required Libraries:
# pip install pandas matplotlib streamlit scikit-learn

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LinearRegression

# ---------------- TITLE ---------------- #
st.title("Sales Trend Visualization & Prediction Dashboard")

# ---------------- LOAD DATA ---------------- #
data = pd.read_csv("sales_data.csv")

# Convert Date Column
data['Order Date'] = pd.to_datetime(data['Order Date'])

# Create Month Number
data['Month_Number'] = range(1, len(data)+1)

# ---------------- DATASET PREVIEW ---------------- #
st.subheader("Dataset Preview")
st.write(data.head())

# ---------------- MONTHLY SALES TREND ---------------- #
monthly_sales = data.groupby(data['Order Date'].dt.month)['Sales'].sum()

st.subheader("Monthly Sales Trend")

fig1, ax1 = plt.subplots(figsize=(10,5))

ax1.plot(monthly_sales.index,
         monthly_sales.values,
         marker='o',
         linewidth=3)

ax1.set_xlabel("Month")
ax1.set_ylabel("Sales")
ax1.set_title("Monthly Sales Trend")
ax1.grid(True)

st.pyplot(fig1)

# ---------------- BAR CHART ---------------- #
st.subheader("Monthly Sales Comparison")

fig2, ax2 = plt.subplots(figsize=(10,5))

ax2.bar(monthly_sales.index,
        monthly_sales.values)

ax2.set_xlabel("Month")
ax2.set_ylabel("Sales")
ax2.set_title("Sales Comparison")

st.pyplot(fig2)

# ---------------- PIE CHART ---------------- #
if 'Category' in data.columns:

    category_sales = data.groupby('Category')['Sales'].sum()

    st.subheader("Category-wise Sales")

    fig3, ax3 = plt.subplots(figsize=(7,7))

    ax3.pie(category_sales.values,
            labels=category_sales.index,
            autopct='%1.1f%%')

    ax3.set_title("Sales by Category")

    st.pyplot(fig3)

# ---------------- HISTOGRAM ---------------- #
st.subheader("Sales Distribution")

fig4, ax4 = plt.subplots(figsize=(10,5))

ax4.hist(data['Sales'], bins=10)

ax4.set_xlabel("Sales")
ax4.set_ylabel("Frequency")
ax4.set_title("Sales Distribution")

st.pyplot(fig4)
st.subheader("Future Sales Prediction")

# Prepare Data
X = data[['Month_Number']]
y = data['Sales']

# Train Model
model = LinearRegression()
model.fit(X, y)

# Predict Future Sales
future_months = np.array([[11], [12], [13]])

predictions = model.predict(future_months)

# Display Prediction Results
st.write("### Predicted Future Sales")

prediction_df = pd.DataFrame({
    'Future Month': [11, 12, 13],
    'Predicted Sales': predictions
})

st.write(prediction_df)

# ---------------- PREDICTION GRAPH ---------------- #
fig5, ax5 = plt.subplots(figsize=(10,5))

# Actual Sales
ax5.plot(data['Month_Number'],
         data['Sales'],
         marker='o',
         linewidth=3,
         label='Actual Sales')

# Prediction Data
future_x = np.concatenate((data['Month_Number'].values,
                           future_months.flatten()))

future_y = np.concatenate((data['Sales'].values,
                           predictions))

# Prediction Line
ax5.plot(future_x,
         future_y,
         linestyle='dashed',
         marker='o',
         linewidth=3,
         label='Predicted Sales')

ax5.set_xlabel("Month")
ax5.set_ylabel("Sales")
ax5.set_title("Sales Prediction")
ax5.legend()
ax5.grid(True)

st.pyplot(fig5)
