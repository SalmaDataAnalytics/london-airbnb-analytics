import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

# Page configuration
st.set_page_config(
    page_title="London Airbnb Analytics",
    page_icon="🏙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Dashboard color palette
TEAL = "#168B85"
NAVY = "#142B3D"
GOLD = "#D4A057"
BLUE = "#507E9C"

# Load dashboard dataset
@st.cache_data
def load_data():
    return pd.read_csv("london_airbnb_dashboard.csv")

df = load_data()

# Dashboard header
st.title("London Airbnb Analytics")
st.markdown("### Market Intelligence & Guest Experience")

st.caption(
    "An interactive dashboard exploring London's "
    "Airbnb market, pricing, guest experience, "
    "and host performance."
)

# Sidebar
st.sidebar.title("Dashboard Filters")
st.sidebar.markdown("Customize your market analysis.")
# Interactive dashboard filters

neighbourhood = st.sidebar.selectbox(
    "Neighbourhood",
    ["All"] + sorted(
        df["neighbourhood_cleansed"].dropna().unique().tolist()
    )
)

room_type = st.sidebar.selectbox(
    "Room Type",
    ["All"] + sorted(
        df["room_type"].dropna().unique().tolist()
    )
)

property_type = st.sidebar.selectbox(
    "Property Type",
    ["All"] + sorted(
        df["property_type"].dropna().unique().tolist()
    )
)

host_status = st.sidebar.selectbox(
    "Host Status",
    ["All", "Superhost", "Non-Superhost"]
)

price_range = st.sidebar.selectbox(
    "Price Range",
    [
        "All Prices",
        "Under 100",
        "100–200",
        "200–500",
        "Over 500"
    ]
)
# Dashboard navigation
tab1, tab2, tab3, tab4 = st.tabs([
    "Market & Location",
    "Accommodation & Property",
    "Pricing & Availability",
    "Guest & Host Experience"
])

with tab1:
    st.subheader("Market & Location Intelligence")

with tab2:
    st.subheader("Accommodation & Property Intelligence")

with tab3:
    st.subheader("Pricing & Availability Intelligence")

with tab4:
    st.subheader("Guest Experience & Host Performance")
