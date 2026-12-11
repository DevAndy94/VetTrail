from pathlib import Path

import streamlit as st


ASSETS = Path(__file__).resolve().parent / "assets"
TOPICS = (
    (
        "Disability compensation",
        "Learn about eligibility, filing a claim, and managing your VA disability benefits.",
        "https://www.va.gov/disability/",
        "disability.jpg",
    ),
    (
        "Education benefits",
        "Explore the GI Bill and other VA education and training benefits.",
        "https://www.va.gov/education/",
        "education.jpg",
    ),
    (
        "Housing assistance",
        "Find VA home loan information, housing grants, and help if you’re at risk of losing housing.",
        "https://www.va.gov/housing-assistance/",
        "housing.jpg",
    ),
    (
        "Careers and employment",
        "Explore career counseling, job training, and employment resources for veterans.",
        "https://www.va.gov/careers-employment/",
        "careers.jpg",
    ),
    (
        "VA health care",
        "Learn how to apply for VA health care and explore covered services.",
        "https://www.va.gov/health-care/",
        "health-care.jpg",
    ),
    (
        "VA forms",
        "Search for official VA forms by keyword, form name, or form number.",
        "https://www.va.gov/forms/",
        "forms.jpg",
    ),
)

st.set_page_config(page_title="VetBridge AI", page_icon="🇺🇸", layout="wide")

st.title("VetBridge AI")
st.write("An independent guide to official VA resources for U.S. veterans.")

tiles_per_row = 3
for row_start in range(0, len(TOPICS), tiles_per_row):
    columns = st.columns(tiles_per_row, border=True)
    for column, (title, description, url, image) in zip(
        columns, TOPICS[row_start : row_start + tiles_per_row]
    ):
        with column:
            st.image(ASSETS / image, width="stretch")
            st.header(title)
            st.write(description)
            st.link_button(f"{title} on VA.gov", url, width="stretch")
