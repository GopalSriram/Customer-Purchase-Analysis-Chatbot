
import os
import json
import pandas as pd
from sentence_transformers import SentenceTransformer

from database import engine

CSV_PATH = "backend_files/shopping_trends.csv"
MODEL_NAME = "all-MiniLM-L6-v2"


def main():
    if not os.path.exists(CSV_PATH):
        raise FileNotFoundError(f"{CSV_PATH} not found")

    print("🔹 Loading CSV...")
    df = pd.read_csv(CSV_PATH)
    df.columns = df.columns.str.strip()

    print("🔹 Writing customer_purchases table...")
    df.to_sql(
        "customer_purchases",
        engine,
        schema="public",              # 🔑 FORCE schema
        if_exists="replace",
        index=False,
        method="multi",
        chunksize=500
    )

    print("🔹 Loading embedding model...")
    model = SentenceTransformer(MODEL_NAME)

    print("🔹 Generating embeddings...")
    embedding_rows = []

    for idx, row in df.iterrows():
        text_desc = (
          f"Customer ID {row['Customer ID']} is a {row['Age']}-year-old "
          f"{row['Gender']} customer who purchased {row['Item Purchased']} "
          f"in the {row['Category']} category. The item cost "
          f"{row['Purchase Amount (USD)']} USD and was purchased in "
          f"{row['Location']}. The product size was {row['Size']} "
          f"and the color was {row['Color']}. The purchase was made "
          f"during the {row['Season']} season and received a review "
          f"rating of {row['Review Rating']}. The customer has a "
          f"subscription status of {row['Subscription Status']}. "
          f"Payment was made using {row['Payment Method']} with "
          f"{row['Shipping Type']} shipping. A discount was "
          f"{'applied' if row['Discount Applied'] == 'Yes' else 'not applied'}, "
          f"and a promo code was "
          f"{'used' if row['Promo Code Used'] == 'Yes' else 'not used'}. "
          f"The customer has made {row['Previous Purchases']} previous purchases, "
          f"prefers {row['Preferred Payment Method']} as a payment method, "
          f"and shops with a {row['Frequency of Purchases']} purchase frequency."
        )


        embedding = model.encode(text_desc).tolist()

        embedding_rows.append({
            "purchase_id": idx + 1,
            "text": text_desc,
            "embedding": json.dumps(embedding)  # ✅ Postgres-safe
        })

    embed_df = pd.DataFrame(embedding_rows)

    print("🔹 Writing purchase_embeddings table...")
    embed_df.to_sql(
        "purchase_embeddings",
        engine,
        schema="public",              # 🔑 FORCE schema
        if_exists="replace",
        index=False,
        method="multi",
        chunksize=200
    )

    print("✅ Ingestion completed successfully")


if __name__ == "__main__":
    main()
