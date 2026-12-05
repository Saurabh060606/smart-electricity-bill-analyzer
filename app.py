from energy_api import fetch_market_data
import streamlit as st
import pickle
import matplotlib.pyplot as plt

# Load AI model
with open("model.pkl", "rb") as file:
    model = pickle.load(file)

st.title("⚡ Smart Electricity Bill Analyzer")

st.write("AI Based Electricity Consumption Prediction")

# User input
units = st.number_input(
    "Enter Current Electricity Units:",
    min_value=0,
    value=150
)

rate = 6

# BILL ANALYSIS
if st.button("Analyze Electricity Bill"):

    # Calculate bill
    bill = units * rate

    st.success(f"Your Electricity Bill: ₹{bill}")

    # AI Prediction
    prediction = model.predict([[units]])[0]

    st.subheader("🤖 AI Prediction")

    st.info(f"Next Month Predicted Units: {prediction:.0f}")

    predicted_bill = prediction * rate

    st.write(
        f"Predicted Next Month Bill: ₹{predicted_bill:.2f}"
    )

    # Graph
    fig, ax = plt.subplots()

    ax.bar(
        ["Current Units", "Predicted Units"],
        [units, prediction]
    )

    ax.set_ylabel("Electricity Units")
    ax.set_title("Electricity Consumption Analysis")

    st.pyplot(fig)

    # Saving tips
    st.subheader("💡 Electricity Saving Tips")

    st.write("1. Switch off unused lights.")
    st.write("2. Use LED bulbs.")
    st.write("3. Avoid unnecessary appliance usage.")


# INDIA ENERGY ATLAS API
st.divider()

st.subheader("⚡ India Energy Atlas - Live Market Data")

if st.button("Fetch Electricity Data"):

    try:
        data = fetch_market_data()

        st.success("API Connected Successfully!")

        # Extract API records
        records = data.get("data", [])

        if records:

            latest = records[0]

            st.subheader("📊 Live Market Dashboard")

            col1, col2 = st.columns(2)

            col1.metric(
                "Market Price",
                f"₹{float(latest['mcp_rs_mwh']):,.2f}/MWh"
            )

            col2.metric(
                "Market Volume",
                f"{float(latest['mcv_mw']):,.2f} MW"
            )

            st.write(
                "Purchase Bid:",
                latest["purchase_bid_mw"], "MW"
            )

            st.write(
                "Sell Bid:",
                latest["sell_bid_mw"], "MW"
            )

            st.write("Region:", latest["region"])

            st.write("Market Type:", latest["market_type"])

            st.write("Timestamp:", latest["timestamp"])

            # Show complete API response
            with st.expander("View Complete API Data"):
                st.json(data)

        else:
            st.warning("No market data available.")

    except Exception as e:
        st.error(f"API Error: {e}")