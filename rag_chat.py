import faiss, json
from sentence_transformers import SentenceTransformer
from llama_cpp import Llama

# Load embedding model
embed_model = SentenceTransformer("all-MiniLM-L6-v2")

# Load FAISS index
index = faiss.read_index("products.index")
texts = json.load(open("texts.json"))

# Load TinyLlama (CPU optimized)
llm = Llama(
    model_path="models/tinyllama.gguf",
    n_ctx=1024,
    n_threads=6   # adjust based on CPU cores
)

def retrieve(query, k=3):
    """Retrieve top-k most relevant products"""
    q_emb = embed_model.encode([query])
    _, idx = index.search(q_emb, k)
    return [texts[i] for i in idx[0]]

def generate_answer(query, chat_history=None):
    """Generate answer with conversation context and source attribution"""

    # Build conversation context if history exists
    context_msgs = ""
    if chat_history and len(chat_history) > 0:
        # Include last 2 exchanges for context
        recent_history = chat_history[-4:] if len(chat_history) > 4 else chat_history
        for msg in recent_history:
            role = "Customer" if msg["role"] == "user" else "Assistant"
            context_msgs += f"{role}: {msg['content']}\n"

    # Retrieve relevant products
    retrieved_products = retrieve(query)

    prompt = f"""You are a helpful shopping assistant. Recommend products from the list below.

PRODUCTS AVAILABLE:
{retrieved_products}

CONVERSATION HISTORY:
{context_msgs}

IMPORTANT RULES:
- Answer directly, do NOT ask questions
- Only recommend products from the list above
- State product names and prices clearly
- If no exact match exists, recommend the closest alternative
- Keep responses under 3 sentences

Customer: {query}
Assistant: Based on our collection,"""

    output = llm(
        prompt,
        max_tokens=150,
        stop=["Customer:", "###", "\n\n\n"],
        temperature=0.7,
        top_p=0.9
    )

    response = output["choices"][0]["text"].strip()

    # Clean up any partial continuations
    if "Customer:" in response:
        response = response.split("Customer:")[0].strip()

    return {
        "answer": response,
        "sources": retrieved_products
    }