# 🧬 CORD-19 Data Exploration (Frameworks Assignment)

## 📘 Overview
This project explores the **CORD-19 research dataset**, focusing on metadata about COVID-19-related research papers.  
It demonstrates data loading, cleaning, analysis, and visualization using **Pandas**, **Matplotlib**, **Seaborn**, and **Streamlit**.

The goal of this assignment is to understand publication trends, top journals, and common topics in COVID-19 research.

---

## 🧰 Tools Used
- **Python 3.13+**
- **Pandas** → Data cleaning and analysis  
- **Matplotlib & Seaborn** → Data visualization  
- **Streamlit** → Interactive dashboard/web app  
- **VS Code / Jupyter Notebook** → Development environment  

---

## 🧩 Project Structure


---

## 🔍 Steps Performed

### **1️⃣ Data Loading and Exploration**
- Loaded the `metadata.csv` file using `pandas.read_csv()`
- Inspected shape, data types, and missing values
- Displayed basic information using `df.info()` and `df.describe()`

### **2️⃣ Data Cleaning and Preparation**
- Removed unnecessary or empty columns  
- Handled missing data in key columns (`title`, `abstract`, `publish_time`)  
- Converted `publish_time` to datetime  
- Extracted the publication `year` for trend analysis  
- Created `abstract_word_count` column for descriptive stats  
- Saved cleaned data as `metadata_cleaned.csv`

### **3️⃣ Data Analysis and Visualization**
- Counted number of papers published per year  
- Identified top journals publishing COVID-19 papers  
- Found common words in research titles  
- Created visualizations:
  - 📈 Publications by Year  
  - 📊 Top 10 Journals  
  - ☁️ Word Cloud of Titles  
  - 🧾 Distribution by Source

### **4️⃣ Streamlit Application**
- Built an interactive web dashboard with **Streamlit**
- Users can:
  - Filter data by year range
  - View publication trends dynamically
  - Explore top journals and title keywords
- Example run command:
  ```bash
  streamlit run app.py
