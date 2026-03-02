import sqlite3
import subprocess
import json
from collections import defaultdict

# ---------- CONFIG ----------
DB_PATH = "amazon_keywords.db"
LLAMA_MODEL = "llama3"  # change if needed
MAX_KEYWORDS = 50       # prevent overloading prompt
# ----------------------------


def fetch_keywords():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT product_name, keyword FROM keywords")
    rows = cursor.fetchall()
    conn.close()

    product_keywords = defaultdict(list)

    for product_name, keyword in rows:
        if len(product_keywords[product_name]) < MAX_KEYWORDS:
            product_keywords[product_name].append(keyword)

    return product_keywords


def generate_listing(product_name, keywords):
    keyword_string = ", ".join(keywords)

    prompt = f"""
You are an Amazon SEO expert.

Write a highly persuasive, keyword-rich Amazon product description.
Make it readable, natural, and conversion optimized.
Do NOT keyword stuff. Blend them naturally.

Product: {product_name}

Target Keywords:
{keyword_string}

Output only the description text.
"""

    result = subprocess.run(
        ["ollama", "run", LLAMA_MODEL],
        input=prompt.encode("utf-8"),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )

    return result.stdout.decode("utf-8").strip()


def save_listing(product_name, description):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO listings (product_name, generated_description) VALUES (?, ?)",
        (product_name, description),
    )

    conn.commit()
    conn.close()


def main():
    products = fetch_keywords()

    for product_name, keywords in products.items():
        print(f"Generating listing for: {product_name}")
        description = generate_listing(product_name, keywords)
        save_listing(product_name, description)
        print("Saved.\n")


if __name__ == "__main__":
    main()