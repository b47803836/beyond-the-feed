from pathlib import Path
import json
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "instagram_posts.xlsx"
OUTPUT = ROOT / "data.js"


df = pd.read_excel(SOURCE)
df = df.rename(columns={
    "Publication data of the Post": "date",
    "Message": "caption",
    "Profile": "profile",
    "Post interaction rate": "rate",
    "Link": "link",
    "Type of Post": "type",
    "Category of Post Content": "category",
})

df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["rate"] = pd.to_numeric(df["rate"], errors="coerce")
df["caption"] = df["caption"].fillna("").astype(str)
df["words"] = df["caption"].str.split().str.len()

records = []
for row in df.itertuples(index=False):
    records.append({
        "d": row.date.strftime("%Y-%m-%d") if pd.notna(row.date) else "",
        "p": row.profile,
        "r": round(float(row.rate) * 100, 6),
        "t": row.type,
        "c": row.category,
        "w": int(row.words),
        "l": row.link,
    })

OUTPUT.write_text(
    "const POSTS = " + json.dumps(records, ensure_ascii=False, separators=(",", ":")) + ";\n",
    encoding="utf-8",
)

print(f"Exported {len(records):,} posts to {OUTPUT}")
