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

st.header("Housing assistance")
st.write("Find VA home loan information, housing grants, and help if you’re at risk of losing housing.")
st.link_button("Housing assistance on VA.gov", "https://www.va.gov/housing-assistance/")

st.header("Careers and employment")
st.write("Explore career counseling, job training, and employment resources for veterans.")
st.link_button("Careers and employment on VA.gov", "https://www.va.gov/careers-employment/")

st.header("VA health care")
st.write("Learn how to apply for VA health care and explore covered services.")
st.link_button("VA health care on VA.gov", "https://www.va.gov/health-care/")

st.header("VA forms")
st.write("Search for official VA forms by keyword, form name, or form number.")
st.link_button("VA forms on VA.gov", "https://www.va.gov/forms/")
