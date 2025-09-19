import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from wordcloud import WordCloud 
import streamlit as st

# Load the CSV file into a DataFrame called 'df'
df = pd.read_csv('metadata.csv')

#==========================================================
# Part 1: Basic exploration
#==========================================================

# a. Check the shape (number of rows, number of columns)
print(df.shape)

# b. See the first 5 rows to get a feel for the data
print(df.head())

# c. Get a summary of the DataFrame: column names, data types, non-null counts
print(df.info())

# d. Check for missing values in key columns we might use
print(df[['publish_time', 'title', 'abstract', 'journal']].isnull().sum())

#============================================================
# Part 2: Data Cleaning and Preparation
#============================================================

# Let's create a new, cleaner DataFrame for analysis.
# We will focus on papers that have a title and a publish time.
clean_df = df.dropna(subset=['title', 'publish_time']).copy()

# For the 'abstract', we can fill missing values with an empty string to avoid errors later.
clean_df['abstract'] = clean_df['abstract'].fillna('')

# Prepare Data for Analysis
# Convert 'publish_time' to datetime. Errors='coerce' will turn invalid dates into NaT (Not a Time)
clean_df['publish_time'] = pd.to_datetime(clean_df['publish_time'], errors='coerce')

# Extract the year from the datetime for yearly analysis
clean_df['publish_year'] = clean_df['publish_time'].dt.year

# Create a new column for the word count of the abstract
clean_df['abstract_word_count'] = clean_df['abstract'].apply(lambda x: len(x.split()))  

#===========================================================
# Part 3: Data Analysis and Visualization
#===========================================================

# a. Basic Analysis
# Count papers by publication year
papers_per_year = clean_df['publish_year'].value_counts().sort_index()

# Identify top 10 journals
top_journals = clean_df['journal'].value_counts().head(10)

# Find most frequent words in titles (simple version)
# First, combine all titles into one big string
all_titles = ' '.join(clean_df['title'].dropna())
# Then split into words and count them
from collections import Counter
word_freq = Counter(all_titles.split())
print(word_freq.most_common(20)) # Show top 20 most common words

# b. Create Visualizations
# Set a style for the plots
plt.style.use('ggplot')

# Plot 1: Publications over time
plt.figure(figsize=(10, 5))
papers_per_year.plot(kind='bar')
plt.title('Number of CORD-19 Publications by Year')
plt.xlabel('Year')
plt.ylabel('Number of Papers')
plt.tight_layout()
plt.savefig('papers_per_year.png') # Save the plot for use in Streamlit
plt.show()

# Plot 2: Top Journals
plt.figure(figsize=(10, 5))
top_journals.plot(kind='barh') # horizontal bar chart
plt.title('Top 10 Journals by Number of Publications')
plt.xlabel('Number of Papers')
plt.tight_layout()
plt.savefig('top_journals.png')
plt.show()

# Plot 3: Word Cloud of Titles
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(all_titles)
plt.figure(figsize=(10, 5))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.title('Word Cloud of Paper Titles')
plt.tight_layout()
plt.savefig('title_wordcloud.png')
plt.show()





