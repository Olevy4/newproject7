import streamlit as st
import pandas as pd
import plotly.express as px

# Title and Description
st.set_page_config(page_title="Titanic Dashboard", layout="wide")
st.title("🚢 Titanic Dataset Dashboard")
st.markdown(
    """
    Explore survival and demographic insights from the Titanic dataset.
    *Filter by class, gender, and visualize key statistics interactively!*
    """
)

# Load Titanic Data
@st.cache_data
def load_data():
    url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
    return pd.read_csv(url)

df = load_data()

# Sidebar Filters
st.sidebar.header("Filter")
pclass = st.sidebar.multiselect(
    "Passenger Class",
    options=df["Pclass"].sort_values().unique(),
    default=df["Pclass"].sort_values().unique(),
)
sex = st.sidebar.multiselect(
    "Sex",
    options=df["Sex"].unique(),
    default=df["Sex"].unique(),
)
embarked = st.sidebar.multiselect(
    "Port of Embarkation",
    options=df["Embarked"].dropna().unique(),
    default=df["Embarked"].dropna().unique(),
)

filtered_df = df[
    df["Pclass"].isin(pclass) &
    df["Sex"].isin(sex) &
    df["Embarked"].isin(embarked)
]

# KPI Metrics
col1, col2, col3 = st.columns(3)
total_passengers = len(filtered_df)
survived = filtered_df["Survived"].sum()
survival_rate = round((survived / total_passengers) * 100, 1) if total_passengers > 0 else 0

col1.metric("Total Passengers", f"{total_passengers}")
col2.metric("Survived", f"{survived}")
col3.metric("Survival Rate (%)", f"{survival_rate}")

# Visualization Section
st.subheader("Survival Distribution by Class & Gender")
fig1 = px.histogram(
    filtered_df, 
    x="Pclass", color="Survived",
    barmode="group", 
    facet_col="Sex", 
    category_orders={"Pclass": [1,2,3]},
    labels={"Survived": "Survived"},
)
st.plotly_chart(fig1, use_container_width=True)

st.subheader("Age Distribution")
fig2 = px.histogram(
    filtered_df, 
    x="Age", nbins=30, 
    color="Survived", 
    labels={"Survived": "Survived"},
    barmode="overlay", 
    opacity=0.7
)
st.plotly_chart(fig2, use_container_width=True)

st.subheader("Fare vs. Age Scatter Plot")
fig3 = px.scatter(
    filtered_df, x="Age", y="Fare", color="Survived",
    hover_data=["Name", "Pclass", "Sex"],
    labels={"Survived": "Survived"}
)
st.plotly_chart(fig3, use_container_width=True)

# Show Data Table
st.subheader("Filtered Data Table")
st.dataframe(
    filtered_df[["PassengerId", "Name", "Sex", "Age", "Pclass", "Fare", "Survived", "Embarked"]]
)