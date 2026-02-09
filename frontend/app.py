import streamlit as st
import requests

st.title("LangChain Chat")

query = st.text_area("Ask something")

if st.button("Send"):
    res = requests.post(
        "http://localhost:8000/chat",
        json={"message": query}
    )
    st.write(res.json()["response"])
