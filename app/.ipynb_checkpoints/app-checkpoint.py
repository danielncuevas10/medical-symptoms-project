import streamlit as st
from pathlib import Path
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parents[1]   # project root
CSV = BASE / "data" / "processed" / "df_cleaned.csv"  # or cleaned_v2.csv

def load_data():
    return pd.read_csv(CSV)

df = load_data()
st.title("Medical Dataset Explorer")

# Simple filter
diag = st.selectbox("Diagnosis", options=['All'] + sorted(df['diagnosis'].dropna().unique().tolist()))
subset = df if diag == 'All' else df[df['diagnosis'] == diag]

st.markdown(f"**Records:** {len(subset)}")
st.dataframe(subset.head(10))

# Plot: diagnosis counts (global)
fig, ax = plt.subplots(figsize=(6,4))
sns.countplot(y='diagnosis', data=df, order=df['diagnosis'].value_counts().index, ax=ax)
ax.set_title("Diagnosis counts")
st.pyplot(fig)