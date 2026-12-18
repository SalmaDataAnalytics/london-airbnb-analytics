
# London Airbnb Analytics
### Market Intelligence & Guest Experience

## Project Overview

An end-to-end data analytics project exploring London's short-term rental market through data cleaning, exploratory data analysis, business intelligence, and interactive data visualization.

The project transforms Airbnb listing data into actionable insights to help hosts, travelers, and market analysts understand pricing patterns, accommodation options, geographical distribution, and guest experience.

## Live Interactive Dashboard

[Explore the London Airbnb Analytics Dashboard](https://london-airbnb-analytics.streamlit.app/)

## Project Objectives

- Understand London's Airbnb market structure.
- Identify geographical patterns and listing concentrations.
- Compare pricing across neighbourhoods, room types, and property types.
- Explore the relationship between pricing, availability, and guest ratings.
- Identify guest experience strengths and improvement opportunities.
- Deliver actionable business insights through an interactive dashboard.

## Dataset Overview

- **Source:** [London Airbnb Dataset – Kaggle](https://www.kaggle.com/datasets/phananh715/london-air-bnb-dataset)
- **Dataset Publisher:** phananh715
- **Reported Dataset License:** MIT
- **Dataset Version:** 1
- Total listings: 96,871
- Unique hosts: 55,646
- Original dataset: 79 features
- Cleaned dataset: 76 features

## Tools & Technologies

| Tool | Purpose |
|---|---|
| Python | Data analysis and application development |
| Pandas | Data cleaning and transformation |
| NumPy | Numerical analysis |
| Matplotlib | Exploratory data visualization |
| Seaborn | Statistical visualization |
| Plotly | Interactive visualizations |
| Google Colab | Data analysis environment |
| Streamlit | Interactive dashboard development |
| GitHub | Version control and project documentation |

## Project Workflow

1. Data Collection
2. Data Understanding
3. Data Cleaning and Preparation
4. Exploratory Data Analysis (EDA)
5. Advanced Statistical Analysis
6. Business KPI Development
7. Interactive Dashboard Development
8. Business Insights and Recommendations
9. Dashboard Testing and Deployment

## Key Performance Indicators

| KPI | Market Value |
|---|---:|
| Total Listings | 96,871 |
| Unique Hosts | 55,646 |
| Median Price | 135 |
| Average Guest Rating | 4.68 / 5 |
| Superhost Rate | 18.08% |
| Average Annual Availability | 144.9 days |
| Price Data Coverage | 63.96% |
| Rating Data Coverage | 75.10% |

## Dashboard Features

### Market & Location Intelligence

- Neighbourhood listing distribution
- Neighbourhood median price comparison
- Interactive geographical map

### Accommodation & Property Intelligence

- Room type distribution
- Most common property types
- Median price comparison by room and property type

### Pricing & Availability Intelligence

- Price distribution analysis
- Interactive outlier exclusion
- Relationship between price and annual availability

### Guest Experience Intelligence

- Guest review score analysis
- Guest experience performance comparison
- Relationship between price and guest rating

### Dynamic Business Insights

- Filter-based market overview
- Market-wide pricing benchmarks
- Guest experience insights
- Dynamic business recommendations

### Interactive Filters

- Neighbourhood
- Room Type
- Property Type
- Host Status
- Price Range

## Key Findings

- Westminster has the highest listing concentration, with 11,385 listings.
- Entire homes and apartments represent approximately 64.9% of the market.
- The overall market median price is 135.
- Approximately 36.04% of listings have missing price information.
- Price outliers substantially influence the mean, making the median a more robust pricing benchmark.
- Communication is the highest-rated guest experience aspect, with an average score of 4.81 out of 5.
- Value is the lowest-rated guest experience aspect, with an average score of 4.62 out of 5, representing a relative improvement opportunity.

## Business Recommendations

- Use median prices as the primary pricing benchmark.
- Compare prices across relevant neighbourhoods and accommodation categories.
- Evaluate pricing relative to amenities and service quality.
- Maintain strong guest communication practices.
- Monitor data coverage when interpreting market insights.
- Consider sample sizes when comparing less common property types.

## Data Quality & Analytical Limitations

- Missing prices and ratings may affect the representativeness of comparisons.
- Price outliers are retained in the dataset and can be excluded from selected visualizations.
- Guest experience analysis uses available scores within the 1-5 rating range.
- Annual availability does not directly measure occupancy or booking demand.
- Observed relationships do not imply causation.
- Selected visualizations display up to 10,000 listings to improve dashboard performance.
- Findings reflect the dataset rather than real-time market conditions.

## Repository Structure

    london-airbnb-analytics/
    ├── .streamlit/
    │   └── config.toml
    ├── .gitignore
    ├── app.py
    ├── london_airbnb_dashboard.csv
    ├── requirements.txt
    └── README.md

## Run Locally

Install the required dependencies:

    pip install -r requirements.txt

Launch the Streamlit application:

    streamlit run app.py

## Skills Demonstrated

- Data Cleaning and Preparation
- Exploratory Data Analysis
- Statistical Analysis
- Data Visualization
- Business Intelligence
- KPI Development
- Interactive Dashboard Development
- Business Insights and Recommendations
- Application Deployment
- Project Documentation

## Author

**Salma Altahir**

Data Analytics Portfolio Project
