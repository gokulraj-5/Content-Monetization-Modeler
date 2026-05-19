import streamlit as st
import pandas as pd
import joblib

# Load model
model = joblib.load("models/best_model.pkl")

st.title("YouTube Ad Revenue Predictor")

st.write(
    "Predict estimated YouTube ad revenue "
    "based on video performance metrics."
)

# User Inputs

views = st.number_input(
    "Views",
    min_value=0
)

likes = st.number_input(
    "Likes",
    min_value=0
)

comments = st.number_input(
    "Comments",
    min_value=0
)

watch_time_minutes = st.number_input(
    "Watch Time Minutes",
    min_value=0.0
)

video_length_minutes = st.number_input(
    "Video Length Minutes",
    min_value=0.0
)

subscribers = st.number_input(
    "Subscribers",
    min_value=0
)

category = st.selectbox(
    "Category",
    [
        "Education",
        "Gaming",
        "Music",
        "Sports",
        "Entertainment"
    ]
)

device = st.selectbox(
    "Device",
    [
        "Mobile",
        "Desktop",
        "Tablet"
    ]
)

country = st.selectbox(
    "Country",
    [
        "USA",
        "India",
        "UK",
        "Canada"
    ]
)

# Predict Button

if st.button("Predict Revenue"):

    # Avoid division by zero

    if views == 0:
        engagement_rate = 0
        likes_per_view = 0
        comments_per_view = 0
        watch_time_per_view = 0

    else:
        engagement_rate = (
            (likes + comments) / views
        )

        likes_per_view = (
            likes / views
        )

        comments_per_view = (
            comments / views
        )

        watch_time_per_view = (
            watch_time_minutes / views
        )

    # Create Input DataFrame

    input_df = pd.DataFrame({

        "views": [views],

        "likes": [likes],

        "comments": [comments],

        "watch_time_minutes": [
            watch_time_minutes
        ],

        "video_length_minutes": [
            video_length_minutes
        ],

        "subscribers": [subscribers],

        "category": [category],

        "device": [device],

        "country": [country],

        "engagement_rate": [
            engagement_rate
        ],

        "likes_per_view": [
            likes_per_view
        ],

        "comments_per_view": [
            comments_per_view
        ],

        "watch_time_per_view": [
            watch_time_per_view
        ],

        "year": [2025],

        "month": [1],

        "day": [1]

    })

    # Prediction

    prediction = model.predict(input_df)

    predicted_usd = prediction[0]

    # Currency conversion mapping

    currency_data = {

        "USA": {
            "symbol": "$",
            "rate": 1,
            "currency": "USD"
        },

        "India": {
            "symbol": "₹",
            "rate": 83,
            "currency": "INR"
        },

        "UK": {
            "symbol": "£",
            "rate": 0.79,
            "currency": "GBP"
        },

        "Canada": {
            "symbol": "C$",
            "rate": 1.36,
            "currency": "CAD"
        }

    }

    # Get selected country currency

    selected_currency = currency_data.get(
        country,
        {
            "symbol": "$",
            "rate": 1,
            "currency": "USD"
        }
    )

    # Convert value

    converted_value = (
        predicted_usd *
        selected_currency["rate"]
    )

    # Display output

    st.success(

        f"Predicted Revenue: "

        f"{selected_currency['symbol']}"

        f"{converted_value:,.2f} "

        f"{selected_currency['currency']}"

    )