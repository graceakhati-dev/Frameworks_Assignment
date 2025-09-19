**CORD-19 Research Dataset Analysis**

**Project Overview**

This project involves a basic analysis of the CORD-19 (COVID-19 Open Research Dataset) metadata to uncover trends and patterns in academic research published during the pandemic. The analysis is presented through an interactive web application built with Streamlit. 

**Key Findings**

**Publication Surge**: The number of scientific publications on COVID-19 peaked in 2020, reflecting the global scientific community's rapid response to the pandemic.

**Prominent Journals:** Leading journals in COVID-19 research included The New England Journal of Medicine, Lancet, and BMJ.

**Common Research Themes:** A word cloud analysis of paper titles revealed that the most frequent terms were 'covid', '19', 'pandemic', 'coronavirus', and 'patients', highlighting the central themes of the research.

**Tech Stack**

Language: Python 3

Libraries: Pandas, Matplotlib, Streamlit, WordCloud

Data Source: CORD-19 Dataset on Kaggle

Project Structure
text
Frameworks_Assignment/
├── app.py                 # Main Streamlit application script
├── cord19_analysis.py     # Python script for data cleaning & analysis
├── metadata.csv           # The dataset
├── README.md              # This file
|-requirements.txt

How to Run This Project Locally
Clone the repository:


bash
git clone https://github.com/graceakhati-dev/Frameworks_Assignment.git

cd Frameworks_Assignment

**Install the required dependencies:**

bash
pip install -r requirements.txt

Download the Data:
Download the metadata.csv file from the CORD-19 dataset on Kaggle and place it in the project root directory.

**Run the Streamlit app:**

bash
streamlit run app.py
The application will open automatically in your web browser.

**Challenges & Learnings**

**Data Quality:** The main challenge was handling the extensive missing data in key columns like abstract and publish_time. This required careful decision-making on whether to fill or drop missing values to avoid biased analysis.

**Streamlit:** This project was an excellent introduction to building interactive web applications directly from Python scripts, making data insights instantly shareable.

**Pandas Proficiency:** The exercise significantly improved my skills in data cleaning, manipulation, and exploration using the Pandas library.
