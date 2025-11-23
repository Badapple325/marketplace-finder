import streamlit as st
import requests

st.title("Marketplace Alert Tool")

keyword = st.text_input("What do you want to buy?")
max_price = st.number_input("Max price ($)", min_value=1, value=200)
email = st.text_input("Your email")

if st.button("Save Search"):
    data = {"keyword": keyword, "maxPrice": max_price, "email": email}
    # Replace with your n8n webhook URL
    requests.post("https://YOUR-N8N-WEBHOOK-URL", json=data)
    st.success("Your search has been saved! You’ll get alerts soon.")