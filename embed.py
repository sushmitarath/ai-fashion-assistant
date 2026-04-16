from sentence_transformers import SentenceTransformer
import faiss, json

model = SentenceTransformer("all-MiniLM-L6-v2")

products = json.load(open("data/products.json"))

texts = [
    f"{p['name']} - {p['description']} - {p['price']}"
    for p in products
]

embeddings = model.encode(texts)

index = faiss.IndexFlatL2(len(embeddings[0]))
index.add(embeddings)

faiss.write_index(index, "products.index")

json.dump(texts, open("texts.json", "w"))

print("✅ Embeddings ready")