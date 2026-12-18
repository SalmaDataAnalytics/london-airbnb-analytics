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
    "An interactive analytics dashboard designed to help "
    "hosts, travelers, and market analysts explore London's "
    "short-term rental market, compare pricing, evaluate "
    "accommodation options, and understand guest experience."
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
# Dynamic data filtering

filtered_df = df.copy()

if neighbourhood != "All":
    filtered_df = filtered_df[
        filtered_df["neighbourhood_cleansed"] == neighbourhood
    ]

if room_type != "All":
    filtered_df = filtered_df[
        filtered_df["room_type"] == room_type
    ]

if property_type != "All":
    filtered_df = filtered_df[
        filtered_df["property_type"] == property_type
    ]

if host_status == "Superhost":
    filtered_df = filtered_df[
        filtered_df["host_is_superhost"] == "t"
    ]

elif host_status == "Non-Superhost":
    filtered_df = filtered_df[
        filtered_df["host_is_superhost"] == "f"
    ]

if price_range == "Under 100":
    filtered_df = filtered_df[filtered_df["price"] < 100]

elif price_range == "100–200":
    filtered_df = filtered_df[
        filtered_df["price"].between(100, 200, inclusive="left")
    ]

elif price_range == "200–500":
    filtered_df = filtered_df[
        filtered_df["price"].between(200, 500)
    ]

elif price_range == "Over 500":
    filtered_df = filtered_df[filtered_df["price"] > 500]

# Display filtered listing count
st.sidebar.metric("Matching Listings", f"{len(filtered_df):,}") 
# ==============================
# Dynamic KPI Calculations
# ==============================

total_listings = len(filtered_df)

unique_hosts = filtered_df["host_id"].nunique()

median_price = filtered_df["price"].median()

guest_rating = filtered_df["review_scores_rating"].mean()

host_status_valid = filtered_df["host_is_superhost"].isin(["t", "f"])

superhost_rate = (
    filtered_df.loc[host_status_valid, "host_is_superhost"]
    .eq("t").mean() * 100
)

avg_availability = filtered_df["availability_365"].mean()

price_coverage = (
    filtered_df["price"].notna().mean() * 100
)

rating_coverage = (
    filtered_df["review_scores_rating"].notna().mean() * 100
)

# Handle missing KPI values
def format_kpi(value, pattern):
    return format(value, pattern) if pd.notna(value) else "N/A"

# ==============================
# KPI Cards Layout
# ==============================

st.markdown("### Key Performance Indicators")

row1 = st.columns(4)

row1[0].metric(
    ":material/home: Total Listings",
    f"{total_listings:,}",
    border=True
)

row1[1].metric(
    ":material/group: Unique Hosts",
    f"{unique_hosts:,}",
    border=True
)

row1[2].metric(
    ":material/payments: Median Price",
    format_kpi(median_price, ",.0f"),
    border=True
)

row1[3].metric(
    ":material/star: Guest Rating",
    f"{guest_rating:.2f} / 5" if pd.notna(guest_rating) else "N/A",
    border=True
)

row2 = st.columns(4)

row2[0].metric(
    ":material/workspace_premium: Superhost Rate",
    f"{superhost_rate:.2f}%" if pd.notna(superhost_rate) else "N/A",
    border=True
)

row2[1].metric(
    ":material/calendar_month: Avg. Availability",
    f"{avg_availability:.1f} days" if pd.notna(avg_availability) else "N/A",
    border=True
)

row2[2].metric(
    ":material/pie_chart: Price Coverage",
    f"{price_coverage:.2f}%" if pd.notna(price_coverage) else "N/A",
    border=True
)

row2[3].metric(
    ":material/fact_check: Rating Coverage",
    f"{rating_coverage:.2f}%" if pd.notna(rating_coverage) else "N/A",
    border=True
)
st.divider()
# Dynamic Business Insights
with st.expander(
    "Dynamic Business Insights",
    expanded=False
):
    st.caption(
        "Actionable insights based on your selected filters."
    )

    if filtered_df.empty:
        st.info(
            "No insights available for the selected filters."
        )

    else:
        # Market Overview
        st.markdown(
            "#### :material/monitoring: Market Overview"
        )

        st.write(
            f"The selected market contains "
            f"**{total_listings:,} listings** across "
            f"**{unique_hosts:,} unique hosts**."
        )

        st.write(
            "Use the dashboard filters to explore specific "
            "market segments and accommodation options."
        )
                # Pricing Intelligence
        st.markdown(
            "#### :material/payments: Pricing Intelligence"
        )

        market_median_price = df["price"].median()

        if (
            pd.notna(median_price)
            and pd.notna(market_median_price)
            and market_median_price > 0
        ):
            price_difference = (
                (median_price - market_median_price)
                / market_median_price * 100
            )

            price_col1, price_col2 = st.columns(2)

            price_col1.metric(
                "Selected Median Price",
                f"{median_price:,.0f}"
            )

            price_col2.metric(
                "Market Median Price",
                f"{market_median_price:,.0f}"
            )

            if price_difference > 0.05:
                st.write(
                    f"The selected segment's median price is "
                    f"**{price_difference:.1f}% higher** "
                    f"than the overall London market median."
                )

            elif price_difference < -0.05:
                st.write(
                    f"The selected segment's median price is "
                    f"**{abs(price_difference):.1f}% lower** "
                    f"than the overall London market median."
                )

            else:
                st.write(
                    "The selected segment's median price "
                    "is in line with the overall market median."
                )

            st.caption(
                "This is a market-wide benchmark based on "
                "available prices, not a like-for-like "
                "property comparison."
            )

        else:
            st.info(
                "Insufficient price data for comparison."
            )
         # Guest Experience Insights
        st.markdown(
            "#### :material/star: Guest Experience Insights"
        )

        experience_columns = {
            "review_scores_accuracy": "Accuracy",
            "review_scores_cleanliness": "Cleanliness",
            "review_scores_checkin": "Check-in",
            "review_scores_communication": "Communication",
            "review_scores_location": "Location",
            "review_scores_value": "Value"
        }

        experience_scores = filtered_df[
            list(experience_columns.keys())
        ].copy()

        experience_scores = experience_scores.where(
            experience_scores.ge(1)
            & experience_scores.le(5)
        )

        experience_means = (
            experience_scores.mean()
            .rename(index=experience_columns)
            .dropna()
        )

        if len(experience_means) >= 2:

            highest_score = experience_means.max()
            lowest_score = experience_means.min()

            strongest = experience_means[
                experience_means == highest_score
            ].index.tolist()

            weakest = experience_means[
                experience_means == lowest_score
            ].index.tolist()

            guest_col1, guest_col2 = st.columns(2)

            guest_col1.metric(
                "Highest-Rated Aspect",
                f"{highest_score:.2f} / 5"
            )

            guest_col1.write(", ".join(strongest))

            guest_col2.metric(
                "Lowest-Rated Aspect",
                f"{lowest_score:.2f} / 5"
            )

            guest_col2.write(", ".join(weakest))

            recommendations = {
                "Accuracy": "Keep listing descriptions and photos accurate.",
                "Cleanliness": "Review cleaning standards and quality checks.",
                "Check-in": "Simplify arrival instructions and check-in procedures.",
                "Communication": "Improve response times and guest communication.",
                "Location": "Provide clearer transport and neighbourhood guidance.",
                "Value": "Review pricing relative to amenities and service quality."
            }

            if highest_score > lowest_score:

                st.markdown("**Business Insight**")

                st.write(
                    f"{', '.join(strongest)} received the highest "
                    f"average rating, while {', '.join(weakest)} "
                    "represents a relative improvement opportunity."
                )

                st.markdown("**Recommendation**")

                for aspect in weakest:
                    st.write(recommendations[aspect])

            else:
                st.info(
                    "All available experience aspects "
                    "have the same average rating."
                )

            st.caption(
                "Insights are based on available guest "
                "scores within the 1-5 rating range."
            )

        else:
            st.info(
                "Insufficient guest review data "
                "for experience comparison."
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

    import plotly.express as px

    # Listings by neighbourhood
    neighbourhood_listings = (
        filtered_df["neighbourhood_cleansed"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    neighbourhood_listings.columns = [
        "Neighbourhood", "Listings"
    ]

    fig_neighbourhood = px.bar(
        neighbourhood_listings,
        x="Listings",
        y="Neighbourhood",
        orientation="h",
        title="Top 10 Neighbourhoods by Listings",
        text="Listings",
        color_discrete_sequence=["#168B89"]
    )

    fig_neighbourhood.update_layout(
        yaxis=dict(autorange="reversed"),
        xaxis_title="Number of Listings",
        yaxis_title=None,
        template="plotly_white",
        height=450
    )

    fig_neighbourhood.update_traces(
        textposition="outside",
        cliponaxis=False
    )

    st.plotly_chart(
        fig_neighbourhood,
        use_container_width=True
    )
    # Median price by neighbourhood
    neighbourhood_prices = (
        filtered_df
        .groupby("neighbourhood_cleansed")["price"]
        .median()
        .dropna()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    neighbourhood_prices.columns = [
        "Neighbourhood", "Median Price"
    ]

    fig_neighbourhood_price = px.bar(
        neighbourhood_prices,
        x="Median Price",
        y="Neighbourhood",
        orientation="h",
        title="Top 10 Neighbourhoods by Median Price",
        text="Median Price",
        color_discrete_sequence=["#168B89"]
    )

    fig_neighbourhood_price.update_layout(
        yaxis=dict(autorange="reversed"),
        xaxis_title="Median Price",
        yaxis_title=None,
        template="plotly_white",
        height=450
    )

    fig_neighbourhood_price.update_traces(
        texttemplate="%{text:,.0f}",
        textposition="outside",
        cliponaxis=False
    )

    st.plotly_chart(
        fig_neighbourhood_price,
        use_container_width=True
    ) 
    # Geographical distribution map
    map_df = filtered_df.dropna(
        subset=["latitude", "longitude"]
    ).copy()

    # Limit map points for better performance
    if len(map_df) > 10000:
        map_df = map_df.sample(
            n=10000,
            random_state=42
        )

    st.markdown("#### Geographical Distribution of Listings")

    st.caption(
        f"Displaying {len(map_df):,} listings on the map "
        "(maximum 10,000 points for performance)."
    )

    if not map_df.empty:

        fig_map = px.scatter_map(
            map_df,
            lat="latitude",
            lon="longitude",
            hover_name="neighbourhood_cleansed",
            hover_data={
                "room_type": True,
                "price": True,
                "latitude": False,
                "longitude": False
            },
            center={"lat": 51.5074, "lon": -0.1278},
            zoom=10,
            height=550,
            map_style="carto-positron",
            color_discrete_sequence=["#168B89"]
        )

        fig_map.update_traces(
            marker=dict(
                size=6,
                opacity=0.55
            )
        )

        fig_map.update_layout(
            margin=dict(l=0, r=0, t=0, b=0)
        )

        st.plotly_chart(
            fig_map,
            use_container_width=True
        )

    else:
        st.info("No listings available for the selected filters.")
with tab2:
    st.subheader("Accommodation & Property Intelligence")
    # Room type distribution
    room_distribution = (
        filtered_df["room_type"]
        .value_counts()
        .reset_index()
    )

    room_distribution.columns = [
        "Room Type", "Listings"
    ]

    fig_room_type = px.pie(
        room_distribution,
        names="Room Type",
        values="Listings",
        hole=0.55,
        title="Room Type Distribution",
        color_discrete_sequence=[
            "#168B89",
            "#264653",
            "#E9C46A",
            "#E76F51"
        ]
    )

    fig_room_type.update_traces(
        textposition="inside",
        textinfo="percent+label"
    )

    fig_room_type.update_layout(
        template="plotly_white",
        height=450,
        legend_title_text="Room Type"
    )

    st.plotly_chart(
        fig_room_type,
        use_container_width=True
    )
        # Top 10 property types
    property_distribution = (
        filtered_df["property_type"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    property_distribution.columns = [
        "Property Type", "Listings"
    ]

    fig_property_type = px.bar(
        property_distribution,
        x="Listings",
        y="Property Type",
        orientation="h",
        title="Top 10 Property Types by Listings",
        text="Listings",
        color_discrete_sequence=["#168B89"]
    )

    fig_property_type.update_layout(
        yaxis=dict(autorange="reversed"),
        xaxis_title="Number of Listings",
        yaxis_title=None,
        template="plotly_white",
        height=450
    )

    fig_property_type.update_traces(
        texttemplate="%{text:,}",
        textposition="outside",
        cliponaxis=False
    )

    st.plotly_chart(
        fig_property_type,
        use_container_width=True
    )
    # Accommodation pricing comparison
    st.markdown("#### Accommodation Pricing Analysis")

    price_col1, price_col2 = st.columns(2)

    # Median price by room type
    room_prices = (
        filtered_df
        .groupby("room_type")["price"]
        .median()
        .dropna()
        .sort_values(ascending=False)
        .reset_index()
    )

    room_prices.columns = ["Room Type", "Median Price"]

    fig_room_price = px.bar(
        room_prices,
        x="Median Price",
        y="Room Type",
        orientation="h",
        title="Median Price by Room Type",
        text="Median Price",
        color_discrete_sequence=["#168B89"]
    )

    # Median price by property type
    property_prices = (
        filtered_df
        .groupby("property_type")["price"]
        .median()
        .dropna()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    property_prices.columns = [
        "Property Type", "Median Price"
    ]

    fig_property_price = px.bar(
        property_prices,
        x="Median Price",
        y="Property Type",
        orientation="h",
        title="Top 10 Property Types by Median Price",
        text="Median Price",
        color_discrete_sequence=["#168B89"]
    )

    # Shared price scale for fair comparison
    max_price = max(
        room_prices["Median Price"].max()
        if not room_prices.empty else 0,
        property_prices["Median Price"].max()
        if not property_prices.empty else 0,
        1
    )

    for fig in [fig_room_price, fig_property_price]:
        fig.update_layout(
            yaxis=dict(autorange="reversed"),
            xaxis_title="Median Price",
            xaxis_range=[0, max_price * 1.15],
            yaxis_title=None,
            template="plotly_white",
            height=450
        )

        fig.update_traces(
            texttemplate="%{text:,.0f}",
            textposition="outside",
            cliponaxis=False
        )

    price_col1.plotly_chart(
        fig_room_price,
        use_container_width=True
    )

    price_col2.plotly_chart(
        fig_property_price,
        use_container_width=True
    )

    st.caption(
        "Median prices are based on available price data. "
        "Property types with few priced listings "
        "may produce less reliable estimates."
    )
with tab3:  
    st.subheader("Pricing & Availability Intelligence")
    # Price distribution analysis
    st.markdown("#### Price Distribution")

    available_prices = filtered_df["price"].dropna()

    price_view = st.radio(
        "Price Distribution View",
        ["Exclude Outliers", "All Prices"],
        horizontal=True,
        key="price_distribution_view"
    )

    if not available_prices.empty:

        # Calculate market-wide IQR boundaries
        q1 = df["price"].quantile(0.25)
        q3 = df["price"].quantile(0.75)
        iqr = q3 - q1

        lower_bound = q1 - 1.5 * iqr
        upper_bound = q3 + 1.5 * iqr

        if price_view == "Exclude Outliers":
            histogram_prices = available_prices[
                available_prices.between(
                    lower_bound, upper_bound
                )
            ]
        else:
            histogram_prices = available_prices

        if not histogram_prices.empty:

            fig_price_distribution = px.histogram(
                x=histogram_prices,
                nbins=50,
                title="Distribution of Listing Prices",
                labels={"x": "Price"},
                color_discrete_sequence=["#168B89"]
            )

            fig_price_distribution.update_layout(
                template="plotly_white",
                xaxis_title="Price",
                yaxis_title="Number of Listings",
                bargap=0.05,
                height=450,
                showlegend=False
            )

            st.plotly_chart(
                fig_price_distribution,
                use_container_width=True
            )

        else:
            st.info(
                "No prices available within the selected range."
            )

        st.caption(
            f"Displaying {len(histogram_prices):,} "
            f"of {len(available_prices):,} available prices. "
            f"Market-wide IQR upper bound: {upper_bound:,.0f}."
        )

    else:
        st.info(
            "No price data available for the selected filters."
        )
    # Price vs availability analysis
    st.markdown("#### Price vs. Availability")

    availability_df = filtered_df.dropna(
        subset=["price", "availability_365"]
    ).copy()

    if price_view == "Exclude Outliers" and not availability_df.empty:
        availability_df = availability_df[
            availability_df["price"].between(
                lower_bound, upper_bound
            )
        ]

    if not availability_df.empty:

        # Limit points for better performance
        scatter_df = availability_df.copy()

        if len(scatter_df) > 10000:
            scatter_df = scatter_df.sample(
                n=10000,
                random_state=42
            )

        fig_price_availability = px.scatter(
            scatter_df,
            x="price",
            y="availability_365",
            hover_name="neighbourhood_cleansed",
            hover_data=["room_type", "property_type"],
            title="Relationship Between Price and Availability",
            color_discrete_sequence=["#168B89"],
            opacity=0.45
        )

        fig_price_availability.update_layout(
            template="plotly_white",
            xaxis_title="Price",
            yaxis_title="Annual Availability (Days)",
            yaxis_range=[-5, 370],
            height=500
        )

        fig_price_availability.update_traces(
            marker=dict(size=6)
        )

        st.plotly_chart(
            fig_price_availability,
            use_container_width=True
        )

        st.caption(
            f"Displaying {len(scatter_df):,} of "
            f"{len(availability_df):,} eligible listings. "
            "Availability does not directly measure "
            "occupancy or booking demand."
        )

    else:
        st.info(
            "No price and availability data "
            "for the selected filters."
        )
with tab4:
    st.subheader("Guest Experience Intelligence")

    # Guest review scores analysis
    st.markdown("#### Guest Review Scores")

    review_metrics = {
        "review_scores_communication": "Communication",
        "review_scores_checkin": "Check-in",
        "review_scores_location": "Location",
        "review_scores_accuracy": "Accuracy",
        "review_scores_cleanliness": "Cleanliness",
        "review_scores_value": "Value"
    }

    review_data = filtered_df[
        list(review_metrics.keys())
    ].copy()

    # Keep review scores within the 1-5 range
    review_data = review_data.where(
        review_data.ge(1) & review_data.le(5)
    )

    review_averages = (
        review_data.mean()
        .dropna()
        .sort_values(ascending=False)
        .reset_index()
    )

    review_averages.columns = [
        "Review Category", "Average Score"
    ]

    review_averages["Review Category"] = (
        review_averages["Review Category"]
        .map(review_metrics)
    )

    if not review_averages.empty:

        fig_review_scores = px.bar(
            review_averages,
            x="Average Score",
            y="Review Category",
            orientation="h",
            title="Average Guest Review Scores",
            text="Average Score",
            color_discrete_sequence=["#168B89"]
        )

        fig_review_scores.update_layout(
            template="plotly_white",
            yaxis=dict(autorange="reversed"),
            xaxis_title="Average Rating (out of 5)",
            xaxis_range=[0, 5.5],
            yaxis_title=None,
            height=450
        )

        fig_review_scores.update_traces(
            texttemplate="%{text:.2f}",
            textposition="outside",
            cliponaxis=False
        )

        st.plotly_chart(
            fig_review_scores,
            use_container_width=True
        )

        st.caption(
            "Average scores are based on available "
            "reviews within the 1-5 rating range."
        )

    else:
        st.info(
            "No review scores available "
            "for the selected filters."
        )
    # Price vs guest rating analysis
    st.markdown("#### Price vs. Guest Rating")

    rating_price_df = filtered_df.dropna(
        subset=["price", "review_scores_rating"]
    ).copy()

    # Validate prices and guest ratings
    rating_price_df = rating_price_df[
        (rating_price_df["price"] > 0)
        & rating_price_df["review_scores_rating"].between(1, 5)
    ]

    rating_price_view = st.radio(
        "Price vs. Rating View",
        ["Exclude Outliers", "All Prices"],
        horizontal=True,
        key="rating_price_view"
    )

    # Calculate market-wide IQR boundaries
    rating_q1 = df["price"].quantile(0.25)
    rating_q3 = df["price"].quantile(0.75)
    rating_iqr = rating_q3 - rating_q1

    rating_lower = rating_q1 - 1.5 * rating_iqr
    rating_upper = rating_q3 + 1.5 * rating_iqr

    if rating_price_view == "Exclude Outliers":
        rating_price_df = rating_price_df[
            rating_price_df["price"].between(
                rating_lower, rating_upper
            )
        ]

    if not rating_price_df.empty:

        rating_scatter_df = rating_price_df.copy()

        # Limit points for better performance
        if len(rating_scatter_df) > 10000:
            rating_scatter_df = rating_scatter_df.sample(
                n=10000,
                random_state=42
            )

        fig_price_rating = px.scatter(
            rating_scatter_df,
            x="price",
            y="review_scores_rating",
            hover_name="neighbourhood_cleansed",
            hover_data=["room_type", "property_type"],
            title="Relationship Between Price and Guest Rating",
            color_discrete_sequence=["#168B89"],
            opacity=0.45
        )

        fig_price_rating.update_layout(
            template="plotly_white",
            xaxis_title="Price",
            yaxis_title="Overall Guest Rating (out of 5)",
            yaxis_range=[0.9, 5.1],
            height=500
        )

        fig_price_rating.update_traces(
            marker=dict(size=6)
        )

        st.plotly_chart(
            fig_price_rating,
            use_container_width=True
        )

        st.caption(
            f"Displaying {len(rating_scatter_df):,} of "
            f"{len(rating_price_df):,} eligible listings. "
            "The relationship does not imply causation."
        )

    else:
        st.info(
            "No price and rating data available "
            "for the selected filters."
        )
