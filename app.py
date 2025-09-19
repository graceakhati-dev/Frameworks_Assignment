# app.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Set the page title
st.set_page_config(page_title="CORD-19 Data Explorer")
st.title("📊 CORD-19 Data Explorer")
st.write("A simple interactive dashboard to explore the COVID-19 research dataset.")

# Load your cleaned data (make sure the file path is correct)
@st.cache_data # This decorator caches the data so it doesn't reload on every interaction
def load_data():
    df = pd.read_csv('metadata.csv')
    # ... (Add your cleaning steps from Part 2 here inside this function) ...
    clean_df = df.dropna(subset=['title', 'publish_time']).copy()
    clean_df['publish_time'] = pd.to_datetime(clean_df['publish_time'], errors='coerce')
    clean_df['publish_year'] = clean_df['publish_time'].dt.year
    return clean_df

df = load_data()

# Sidebar for user input
st.sidebar.header("Filters")
year_range = st.sidebar.slider(
    "Select Year Range",
    min_value=int(df['publish_year'].min()),
    max_value=int(df['publish_year'].max()),
    value=(2020, 2021) # default range
)

# Filter data based on selection
filtered_df = df[(df['publish_year'] >= year_range[0]) & (df['publish_year'] <= year_range[1])]

# Main area displays results
st.header("Overview")
col1, col2 = st.columns(2)
col1.metric("Total Papers in Dataset", df.shape[0])
col2.metric("Papers in Selected Range", filtered_df.shape[0])

st.header("Visualizations")
st.subheader("Publications by Year")

# We'll create a simple chart directly in Streamlit
year_counts = filtered_df['publish_year'].value_counts().sort_index()
st.bar_chart(year_counts)

st.subheader("Sample of the Data")
st.dataframe(filtered_df[['title', 'journal', 'publish_year']].head(10))

# To display the images we saved earlier
st.image('papers_per_year.png')
st.image('top_journals.png')