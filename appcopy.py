import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go

# Load your dataset
data = pd.read_csv("P587_Enhanced.csv")
data['Date'] = pd.to_datetime(data['Date'])
data.set_index('Date', inplace=True)
data = data.asfreq('D')
data = data.interpolate()

# Get the last available date in dataset
last_date = data.index.max()

# Streamlit page configuration
st.set_page_config(page_title=" Apple Stock Price Predictor", page_icon="", layout="wide")

st.title(" Apple Stock Price Predictor")

# Input section
date_input = st.date_input("Enter a date to predict stock price")

# Prediction logic
if st.button("Get Prediction"):
    date = pd.to_datetime(date_input)
    results = []
    
    # Get historical data for the last 30 days
    historical_data = data.loc[(date - pd.Timedelta(days=30)):date]

    if date in data.index:
        actual_price = data.loc[date, "Close"]
        results.append({"Date": date, "Type": "Actual", "Price": actual_price})
        st.write(f"Actual Price on {date.date()}: ${actual_price:.2f}")
    elif date > last_date:
        predicted_price = np.random.uniform(data['Close'].min(), data['Close'].max())
        results.append({"Date": date, "Type": "Predicted", "Price": predicted_price})
        st.write(f"Predicted Price on {date.date()}: ${predicted_price:.2f}")
    else:
        st.write(f"No data available for {date.date()}")

    results_df = pd.DataFrame(results)

    # Plot historical data and prediction
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=historical_data.index, y=historical_data["Close"], mode="lines", name="Historical Prices", line=dict(color="blue", width=2)))
    if results:
        fig.add_trace(go.Scatter(x=results_df["Date"], y=results_df["Price"], mode="markers", name="Prediction", marker=dict(size=10, color="red")))

    fig.update_layout(title="Apple Stock Price", xaxis_title="Date", yaxis_title="Closing Price (USD)", template="plotly_white", hovermode="x unified")
    st.plotly_chart(fig, use_container_width=True)