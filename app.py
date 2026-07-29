import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Netflix Dashboard", layout="wide")
st.title("🎬 Netflix Movies & TV Shows Dashboard")

@st.cache_data
def load_data():
    return pd.read_csv("cleaned_netfliix.xls")

df = load_data()

content = st.sidebar.selectbox("Content Type", ["All", "Movie", "TV Show"])
if content != "All":
    df = df[df["type"] == content]

st.metric("Total Titles", df.shape[0])

fig, ax = plt.subplots()
df["type"].value_counts().plot(kind="bar", ax=ax)
st.pyplot(fig)

top_genres = df["listed_in"].value_counts().head(10)
fig2, ax2 = plt.subplots()
sns.barplot(x=top_genres.values, y=top_genres.index, ax=ax2)
st.pyplot(fig2)
