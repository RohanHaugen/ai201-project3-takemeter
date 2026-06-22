"""
r/soccer post collector — reads from manually saved JSON files.

Steps:
  1. In your browser, visit each URL and save the page (Ctrl+S):
       https://www.reddit.com/r/soccer/hot.json?limit=100          → save as hot.json
       https://www.reddit.com/r/soccer/top.json?limit=100&t=month  → save as top.json
       https://www.reddit.com/r/soccer/search.json?q=Match+Thread&sort=new&limit=100 → save as match.json
  2. Put all three files in the same folder as this script.
  3. pip install pandas
  4. python scrape_rsoccer_json.py

Output: rsoccer_raw.csv with columns: text, label, notes
"""

import json
import pandas as pd
from pathlib import Path

OUTPUT_FILE = "rsoccer_raw.csv"

def clean(text: str) -> str:
    return " ".join(text.split())

def load_json(filename: str) -> dict | None:
    path = Path(filename)
    if not path.exists():
        print(f"  Skipping {filename} — file not found")
        return None
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def extract_posts(data: dict) -> list[dict]:
    rows = []
    for post in data["data"]["children"]:
        pd_ = post["data"]
        text = clean(pd_.get("selftext") or pd_.get("title", ""))
        if len(text) < 50 or text in ("[deleted]", "[removed]", ""):
            continue
        rows.append({"text": text})
    return rows

def main():
    all_rows = []

    print("Loading hot.json...")
    hot = load_json("hot.json")
    if hot:
        rows = extract_posts(hot)
        print(f"  → {len(rows)} posts")
        all_rows += rows

    print("Loading top.json...")
    top = load_json("top.json")
    if top:
        rows = extract_posts(top)
        print(f"  → {len(rows)} posts")
        all_rows += rows

    print("Loading topyear.json...")
    topyear = load_json("topyear.json")
    if topyear:
        rows = extract_posts(topyear)
        print(f"  → {len(rows)} posts")
        all_rows += rows

    if not all_rows:
        print("\nNo data found — make sure hot.json, top.json, and topyear.json are in this folder.")
        return

    df = pd.DataFrame(all_rows)
    df["_dedup"] = df["text"].str[:80]
    df = df.drop_duplicates(subset="_dedup").drop(columns="_dedup")
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)

    df["label"] = ""  # fill in: analysis, hot_take, or reaction
    df["notes"] = ""  # fill in: anything that gave you genuine pause

    df = df[["text", "label", "notes"]]

    df.to_csv(OUTPUT_FILE, index=False)
    print(f"\nDone. {len(df)} posts saved to {OUTPUT_FILE}")
    print(f"\nOpen {OUTPUT_FILE} and fill in the 'label' column: analysis, hot_take, or reaction")
    print("Use 'notes' to record anything that gave you genuine pause.")

if __name__ == "__main__":
    main()