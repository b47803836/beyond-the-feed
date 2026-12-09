"""Reproduce the core findings shown in the dashboard."""

import pandas as pd


FILE = "data/instagram_posts.xlsx"

df = pd.read_excel(FILE).rename(columns={
    "Publication data of the Post": "publication_date",
    "Message": "caption",
    "Profile": "profile",
    "Post interaction rate": "interaction_rate",
    "Link": "post_link",
    "Type of Post": "post_type",
    "Category of Post Content": "content_category",
})

df["publication_date"] = pd.to_datetime(df["publication_date"], errors="coerce")
df["interaction_rate"] = pd.to_numeric(df["interaction_rate"], errors="coerce")
df["interaction_percent"] = df["interaction_rate"] * 100
df["caption_word_count"] = df["caption"].fillna("").astype(str).str.split().str.len()

threshold = df["interaction_rate"].quantile(0.75)
df["high_engagement"] = df["interaction_rate"] >= threshold

print("Posts:", len(df))
print("Profiles:", df["profile"].nunique())
print("Mean interaction (%):", round(df["interaction_percent"].mean(), 2))
print("Median interaction (%):", round(df["interaction_percent"].median(), 2))

print("\nMedian interaction by post type:")
print(df.groupby("post_type")["interaction_percent"].median().sort_values(ascending=False).round(2))

print("\nHigh-engagement share by content category:")
print((df.groupby("content_category")["high_engagement"].mean() * 100).sort_values(ascending=False).round(1))

print("\nCaption length correlation:", round(df["caption_word_count"].corr(df["interaction_rate"]), 2))
