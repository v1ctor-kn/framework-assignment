import pandas as pd

# --- Load the raw metadata file ---
df=pd.read_csv(r'C:\Users\USER\Documents\metadata_folder\metadata.csv', low_memory=False)

# --- Select useful columns only ---
cols_to_keep = ['title', 'abstract', 'publish_time', 'authors', 'journal', 'source_x']
df = df[cols_to_keep]

# --- Handle missing values ---
df = df.dropna(subset=['title', 'abstract'], how='all')  # drop if both missing
df['journal'] = df['journal'].fillna('Unknown')

# --- Convert publish_time to datetime ---
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year

# --- Add helper columns ---
df['title_word_count'] = df['title'].fillna("").apply(lambda x: len(x.split()))
df['abstract_word_count'] = df['abstract'].fillna("").apply(lambda x: len(x.split()))

# --- Save cleaned dataset ---
output_path = r"C:\Users\USER\Documents\metadata_cleaned.csv"
df.to_csv(output_path, index=False)

print("✅ Cleaned dataset saved to:", output_path)
print("Shape:", df.shape)
print(df.head(5))
