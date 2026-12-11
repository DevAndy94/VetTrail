from base64 import b64encode
from html import escape
from pathlib import Path

import streamlit as st


PROJECT = Path(__file__).resolve().parent
ASSETS = PROJECT / "assets"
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

st.set_page_config(page_title="VetTrail", page_icon="🇺🇸", layout="wide")


def asset_source(filename, media_type):
    encoded = b64encode((ASSETS / filename).read_bytes()).decode("ascii")
    return f"data:{media_type};base64,{encoded}"


def resource_tile(title, description, url, image):
    return f"""
        <article class="vb-tile">
            <img class="vb-tile-image" src="{asset_source(image, 'image/jpeg')}" alt="">
            <div class="vb-tile-body">
                <h2>{escape(title)}</h2>
                <p>{escape(description)}</p>
                <a href="{escape(url)}" target="_blank" rel="noopener noreferrer"
                   aria-label="{escape(title)} on VA.gov (opens in a new tab)">
                    Open on VA.gov <span aria-hidden="true">↗</span>
                </a>
            </div>
        </article>
    """


tiles = "".join(resource_tile(*topic) for topic in TOPICS)
st.html(f"""
    <style>
        @font-face {{
            font-family: "Roboto Slab";
            src: url("{asset_source('fonts/roboto-slab.ttf', 'font/ttf')}") format("truetype");
            font-weight: 100 900;
            font-display: swap;
        }}

        @font-face {{
            font-family: "Source Sans 3";
            src: url("{asset_source('fonts/source-sans-3.ttf', 'font/ttf')}") format("truetype");
            font-weight: 200 900;
            font-display: swap;
        }}
    </style>
""")
st.html(PROJECT / "styles.css")
st.html(f"""
    <div class="vb-page">
        <header class="vb-masthead">
            <div class="vb-compass" aria-hidden="true">
                <span class="vb-compass-north">N</span>
                <span class="vb-compass-east">E</span>
                <span class="vb-compass-south">S</span>
                <span class="vb-compass-west">W</span>
                <span class="vb-compass-rose"></span>
            </div>
            <div class="vb-heading">
                <h1>VetTrail</h1>
                <p>Find your starting point for VA benefits and services</p>
            </div>
            <img class="vb-flag"
                 src="{asset_source('united-states.svg', 'image/svg+xml')}"
                 alt="United States flag">
        </header>
        <section class="vb-grid" aria-label="VA resources">{tiles}</section>
        <footer class="vb-footer">An independent guide to official VA resources.</footer>
    </div>
""")
