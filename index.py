import pandas as pd
df=pd.read_csv(r'C:\Users\USER\Documents\metadata_folder\metadata.csv')
 # Basic info
# --- Basic Exploration ---

# Check shape (rows, columns)
print("Shape of the dataset:", df.shape)

# Preview first few rows
print("\nFirst 5 rows:")
print(df.head())

# Check column names and data types
print("\nColumn names and data types:")
print(df.dtypes)

# Summary info (non-null counts, memory usage)
print("\nDataset Info:")
print(df.info())

# Check missing values per column (top 20)
print("\nMissing values (top 20):")
print(df.isnull().sum().sort_values(ascending=False).head(20))

# Basic statistics for numeric columns
print("\nDescriptive statistics:")
print(df.describe())

# Optional: save a small sample to CSV for quick viewing
df.head(100).to_csv("metadata_sample.csv", index=False)
print("\nSaved first 100 rows to metadata_sample.csv for inspection.")

# --- Part 2: Data Cleaning and Preparation ---

import numpy as np

# 1️⃣  Handle missing data ----------------------------------------------------
print("\n=== Missing values before cleaning ===")
print(df.isnull().sum().sort_values(ascending=False).head(10))

# Remove rows where the title or publish_time is missing (these are essential)
df = df.dropna(subset=['title', 'publish_time'])

# Fill missing abstracts with an empty string (instead of NaN)
df['abstract'] = df['abstract'].fillna('')

# For columns like journal or authors, fill NAs with 'Unknown'
for col in ['journal', 'authors', 'source_x']:
    if col in df.columns:
        df[col] = df[col].fillna('Unknown')

print("\nAfter basic NA handling:")
print(df.isnull().sum().sort_values(ascending=False).head(10))


# 2️⃣  Convert publish_time to datetime and extract year -----------------------
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year

# Remove any rows where year couldn't be parsed (optional)
df = df.dropna(subset=['year'])

print("\nConverted 'publish_time' to datetime and extracted 'year'.")
print("Year range:", int(df['year'].min()), "to", int(df['year'].max()))


# 3️⃣  Create new columns for text analysis -----------------------------------
df['title'] = df['title'].astype(str)
df['abstract'] = df['abstract'].astype(str)

df['title_word_count'] = df['title'].apply(lambda x: len(x.split()))
df['abstract_word_count'] = df['abstract'].apply(lambda x: len(x.split()))

print("\nAdded word count columns:")
print(df[['title_word_count', 'abstract_word_count']].describe())


# 4️⃣  Save cleaned dataset ----------------------------------------------------
df.to_csv('metadata_cleaned.csv', index=False)
print("\n✅ Cleaned dataset saved as 'metadata_cleaned.csv'")

# --- Part 3: Data Analysis and Visualization ---

import matplotlib.pyplot as plt
import seaborn as sns

# Ensure Seaborn style
sns.set(style="whitegrid")

# Load the cleaned data (optional if df already in memory)
df = pd.read_csv("metadata_cleaned.csv", low_memory=False)

print("\n✅ Loaded cleaned data for analysis. Shape:", df.shape)

# -------------------------------
# 1️⃣ Publications by Year
# -------------------------------
year_counts = df['year'].value_counts().sort_index()

plt.figure(figsize=(8,4))
sns.barplot(x=year_counts.index.astype(int), y=year_counts.values)
plt.title('Number of Publications per Year')
plt.xlabel('Year')
plt.ylabel('Number of Papers')
plt.tight_layout()
plt.savefig('publications_by_year.png')
plt.show()
print("\nSaved plot: publications_by_year.png")

# -------------------------------
# 2️⃣ Top Journals
# -------------------------------
if 'journal' in df.columns:
    top_journals = df['journal'].value_counts().head(10)

    plt.figure(figsize=(8,5))
    sns.barplot(y=top_journals.index, x=top_journals.values)
    plt.title('Top 10 Journals by Number of Papers')
    plt.xlabel('Number of Papers')
    plt.ylabel('Journal')
    plt.tight_layout()
    plt.savefig('top_journals.png')
    plt.show()
    print("Saved plot: top_journals.png")

# -------------------------------
# 3️⃣ Top Sources
# -------------------------------
if 'source_x' in df.columns:
    top_sources = df['source_x'].value_counts().head(10)

    plt.figure(figsize=(8,5))
    sns.barplot(y=top_sources.index, x=top_sources.values)
    plt.title('Top 10 Data Sources')
    plt.xlabel('Number of Papers')
    plt.ylabel('Source')
    plt.tight_layout()
    plt.savefig('top_sources.png')
    plt.show()
    print("Saved plot: top_sources.png")

# -------------------------------
# 4️⃣ Word Cloud of Paper Titles
# -------------------------------
try:
    from wordcloud import WordCloud
    all_titles = ' '.join(df['title'].astype(str))
    wordcloud = WordCloud(width=800, height=400, background_color='white').generate(all_titles)

    plt.figure(figsize=(10,5))
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.axis('off')
    plt.title("Most Frequent Words in Paper Titles")
    plt.tight_layout()
    plt.savefig('wordcloud_titles.png')
    plt.show()
    print("Saved plot: wordcloud_titles.png")

except ImportError:
    print("⚠️ WordCloud package not installed. Run 'pip install wordcloud' to generate word clouds.")

# -------------------------------
# 5️⃣ Distribution of Papers by Year and Source
# -------------------------------
if 'source_x' in df.columns:
    plt.figure(figsize=(10,6))
    sns.countplot(data=df, x='year', hue='source_x', order=sorted(df['year'].dropna().unique()))
    plt.title('Publications by Year and Source')
    plt.xlabel('Year')
    plt.ylabel('Number of Papers')
    plt.legend(title='Source', bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()
    plt.savefig('papers_by_year_source.png')
    plt.show()
    print("Saved plot: papers_by_year_source.png")

print("\n✅ Part 3 complete! All plots have been generated and saved.")

# app.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# Streamlit page setup
st.set_page_config(page_title="CORD-19 Data Explorer", layout="wide")

st.title("📊 CORD-19 Data Explorer")
st.write("An interactive app to explore COVID-19 research metadata from the CORD-19 dataset.")

# === Load Data ===
@st.cache_data
def load_data():
    df = pd.read_csv("metadata_cleaned.csv", low_memory=False)
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    df['year'] = df['publish_time'].dt.year
    return df

df = load_data()

st.sidebar.header("🔍 Filters")

# === Sidebar Filters ===
min_year = int(df['year'].min())
max_year = int(df['year'].max())
year_range = st.sidebar.slider("Select Year Range", min_year, max_year, (min_year, max_year))

filtered_df = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

journals = sorted(filtered_df['journal'].dropna().unique().tolist())
selected_journal = st.sidebar.selectbox("Filter by Journal (optional)", ["All"] + journals)

if selected_journal != "All":
    filtered_df = filtered_df[filtered_df['journal'] == selected_journal]

st.sidebar.write(f"Total papers in view: {len(filtered_df)}")

# === Display Sample Data ===
st.subheader("📄 Sample of Data")
st.dataframe(filtered_df.head(20))

# === Visualization 1: Publications by Year ===
st.subheader("📈 Publications Over Time")
year_counts = filtered_df['year'].value_counts().sort_index()

fig, ax = plt.subplots(figsize=(8,4))
sns.barplot(x=year_counts.index.astype(int), y=year_counts.values, ax=ax)
ax.set_xlabel("Year")
ax.set_ylabel("Number of Papers")
ax.set_title("Publications by Year")
st.pyplot(fig)

# === Visualization 2: Top Journals ===
if 'journal' in filtered_df.columns:
    st.subheader("🏛️ Top Journals")
    top_journals = filtered_df['journal'].value_counts().head(10)
    fig, ax = plt.subplots(figsize=(8,5))
    sns.barplot(y=top_journals.index, x=top_journals.values, ax=ax)
    ax.set_xlabel("Number of Papers")
    ax.set_ylabel("Journal")
    st.pyplot(fig)

# === Visualization 3: Word Cloud of Titles ===
st.subheader("☁️ Word Cloud of Paper Titles")
all_titles = " ".join(filtered_df['title'].dropna().astype(str))
if len(all_titles.strip()) > 0:
    wc = WordCloud(width=800, height=400, background_color='white').generate(all_titles)
    fig, ax = plt.subplots(figsize=(10,5))
    ax.imshow(wc, interpolation='bilinear')
    ax.axis('off')
    st.pyplot(fig)
else:
    st.write("No titles available for selected filters.")

# === Summary Statistics ===
st.subheader("📊 Summary Statistics")
st.write(filtered_df[['title_word_count', 'abstract_word_count']].describe())

st.success("✅ App loaded successfully! Explore filters on the left to change what’s displayed.")


