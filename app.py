'''import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import pyodbc

# ----- Title -----
st.title("Banggood Products Dashboard")

# ----- Load CSV -----
st.sidebar.header("Data Source")
data_source = st.sidebar.radio("Select Data Source:", ("CSV", "SQL Server"))

if data_source == "CSV":
    df = pd.read_csv("banggood_products_with_category_final.csv")
elif data_source == "SQL Server":
    server = 'DESKTOP-3QNPVC1'
    database = 'bangoodsdb'
    conn = pyodbc.connect(
        f'DRIVER={{SQL Server}};SERVER={server};DATABASE={database};Trusted_Connection=yes;'
    )
    df = pd.read_sql("SELECT * FROM dbo.Products", conn)
    conn.close()

st.write("Total products:", len(df))
st.dataframe(df.head(10))

# ----- Price Distribution per Category -----
st.subheader("Price Distribution per Category")
plt.figure(figsize=(8,5))
sns.histplot(df, x='price', hue='category', multiple='stack', bins=30)
st.pyplot(plt)

# ----- Rating vs Price -----
st.subheader("Rating vs Price Scatter Plot")
plt.figure(figsize=(8,5))
sns.scatterplot(x='price', y='rating', hue='category', data=df)
st.pyplot(plt)

# ----- Top Reviewed Products -----
st.subheader("Top 10 Reviewed Products")
top_reviewed = df.sort_values('review_count', ascending=False).head(10)
plt.figure(figsize=(8,5))
sns.barplot(y='title', x='review_count', data=top_reviewed)
st.pyplot(plt)'''

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Banggood Product Analysis", layout="wide")
st.title("Banggood Products Analysis Dashboard")

# Load CSV
df = pd.read_csv("banggood_products_with_category_final.csv")

# Sidebar filters
categories = df['category'].unique().tolist()
selected_categories = st.sidebar.multiselect("Select Categories", categories, default=categories)
filtered_df = df[df['category'].isin(selected_categories)]

# ----- Price Distribution -----
st.header("Price Distribution per Category")
plt.figure(figsize=(10,5))
sns.boxplot(x="category", y="price", data=filtered_df)
plt.xticks(rotation=45)
plt.title("Price Distribution per Category")
plt.xlabel("Category")
plt.ylabel("Price")
st.pyplot(plt.gcf())
plt.clf()

# ----- Rating vs Price -----
if "rating" in filtered_df.columns:
    st.header("Rating vs Price")
    plt.figure(figsize=(8,5))
    sns.scatterplot(x="price", y="rating", data=filtered_df)
    plt.title("Rating vs Price")
    plt.xlabel("Price")
    plt.ylabel("Rating")
    st.pyplot(plt.gcf())
    plt.clf()

    # Correlation
    corr = filtered_df["price"].corr(filtered_df["rating"])
    st.write(f"Correlation between Price and Rating: **{corr:.2f}**")

# ----- Top Products by Reviews -----
if "review_count" in filtered_df.columns:
    st.header("Top 10 Products by Review Count")
    top_reviews = filtered_df.sort_values("review_count", ascending=False).head(10)
    st.dataframe(top_reviews[["title", "review_count", "rating", "price", "category"]])

# ----- Best Value Products per Category -----
if "rating" in filtered_df.columns:
    filtered_df["value_metric"] = filtered_df["rating"] / filtered_df["price"]
    best_value = filtered_df.groupby("category")["value_metric"].idxmax()
    st.header("Best Value Products per Category")
    st.dataframe(filtered_df.loc[best_value][["title", "category", "price", "rating", "value_metric"]])

# ----- Title Length Distribution -----
if "title_length" in filtered_df.columns:
    st.header("Title Length Distribution")
    plt.figure(figsize=(8,5))
    sns.histplot(filtered_df["title_length"], bins=20, kde=True)
    plt.title("Title Length Distribution")
    plt.xlabel("Number of Words in Title")
    plt.ylabel("Number of Products")
    st.pyplot(plt.gcf())
    plt.clf()

st.write("Dashboard auto-generated with all analysis!")
