import pandas as pd

# === 1. Load the raw data ===
df = pd.read_csv(r"C:\Users\USER\Documents\metadata_folder\metadata.csv", low_memory=False)
print("✅ Original shape:", df.shape)

# === 2. Select only useful columns ===
useful_columns = ['title', 'abstract', 'publish_time', 'authors', 'journal', 'source_x']
df = df[useful_columns]
print("✅ After keeping useful columns:", df.shape)

# === 3. Handle missing data ===
df = df.dropna(subset=['title', 'abstract'], how='all')  # drop if both missing
df['journal'] = df['journal'].fillna('Unknown')

# === 4. Convert publish_time to datetime and extract year ===
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year

# === 5. Add helper columns ===
df['title_word_count'] = df['title'].fillna("").apply(lambda x: len(x.split()))
df['abstract_word_count'] = df['abstract'].fillna("").apply(lambda x: len(x.split()))

# === 6. Save cleaned data ===
output_path = r"C:\Users\USER\Documents\PLP DOCUMENTS\PYTHON MODULE\python framework panda\metadata_cleaned.csv"
df.to_csv(output_path, index=False)

print("✅ Cleaned data saved successfully to:", output_path)
print("✅ New shape:", df.shape)
print("\n📊 Sample of cleaned data:")
print(df.head(5))
