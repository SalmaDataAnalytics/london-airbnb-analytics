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
