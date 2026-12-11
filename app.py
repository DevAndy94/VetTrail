import streamlit as st

st.set_page_config(page_title="VetBridge AI", page_icon="🇺🇸")

st.title("VetBridge AI")
st.write("An independent guide to official VA resources for U.S. veterans.")

st.header("Disability compensation")
st.write("Learn about eligibility, filing a claim, and managing your VA disability benefits.")
st.link_button("Disability compensation on VA.gov", "https://www.va.gov/disability/")

st.header("Education benefits")
st.write("Explore the GI Bill and other VA education and training benefits.")
st.link_button("Education benefits on VA.gov", "https://www.va.gov/education/")
