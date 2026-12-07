import pandas as pd
import streamlit as st

st.set_page_config(page_title="My Data Quest", layout="wide")

# 1. THE QUESTION
st.title("Which genre of songs are you more into?")
st.caption("By Shaikha · Dataset: Music Streaming Data")

# 2. LOAD THE DATA
@st.cache_data
def load_data():
    return pd.read_csv("music_tracks.csv")

df = load_data()
with st.expander("Peek at the raw data"):
    st.dataframe(df.head(20))
    st.write("Missing values:", df.isna().sum())



# 3. CLEAN IT
clean = df.copy()
clean = df.copy()

# Remove extra spaces from column names and text
clean.columns = clean.columns.str.strip()

for col in clean.select_dtypes(include="object").columns:
    clean[col] = clean[col].str.strip()

# Fix missing values
clean = clean.dropna(subset=["duration_sec", "streams_millions"])

# Convert columns to numbers
clean["duration_sec"] = pd.to_numeric(clean["duration_sec"], errors="coerce")
clean["streams_millions"] = pd.to_numeric(clean["streams_millions"], errors="coerce")

# Remove missing values and impossible values
clean = clean.dropna(subset=["duration_sec", "streams_millions"])
clean = clean[(clean["duration_sec"] > 0) & (clean["streams_millions"] >= 0)]

# Remove duplicates
clean = clean.drop_duplicates()

st.write("Cleaned data:")
st.dataframe(clean.head(20))
st.header("What I cleaned")
st.write("I removed extra spaces from column names and text, fixed missing values, converted columns to numbers, removed impossible values, and eliminated duplicates.")


# 4. CHARTS
st.header("What the data shows")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Chart 1: Average Streams by Year")
    yearly = clean.groupby("release_year")["streams_millions"].mean()
    st.line_chart(yearly)

with col2:
    st.subheader("Chart 2: Average Streams by Genre")
    genre_data = clean.groupby("genre")["streams_millions"].mean()
    st.bar_chart(genre_data)

st.subheader("Chart 3: Song Duration vs Streams")
st.scatter_chart(clean, x="duration_sec", y="streams_millions")

