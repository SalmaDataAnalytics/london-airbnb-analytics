import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="London Airbnb Analytics",
    page_icon="🏙️",
    layout="wide"
)

# Load dashboard dataset
@st.cache_data
def load_data():
    return pd.read_csv("london_airbnb_dashboard.csv")

df = load_data()

# Dashboard header
st.title("London Airbnb Analytics")
st.subheader("Market Intelligence & Guest Experience")

# Data loading validation
st.success("Dashboard dataset loaded successfully!")

col1, col2 = st.columns(2)

col1.metric("Total Listings", f"{len(df):,}")
col2.metric("Dataset Columns", df.shape[1])
