# AI Shopping Agent - Luxury Fashion Assistant

A RAG-powered AI shopping assistant for luxury Indian fashion using FAISS, TinyLlama, and Streamlit.

## Architecture

```
User Query → Streamlit UI → FAISS Vector Search → TinyLlama (llama.cpp) → Styled Response
```

### Components:
- **Streamlit**: Modern chat-based UI
- **FAISS**: Fast similarity search for product retrieval
- **TinyLlama (1.1B)**: Lightweight LLM via llama.cpp for response generation
- **Sentence Transformers**: Product embeddings (all-MiniLM-L6-v2)
- **RAG**: Retrieval Augmented Generation for accurate product recommendations

## Project Structure

```
BasicFineTuneProject/
├── data/
│   └── products.json          # Product catalog (20 items)
├── models/
│   └── tinyllama.gguf         # TinyLlama 1.1B model (637MB)
├── embed.py                   # Creates FAISS index
├── rag_chat.py                # RAG logic (retrieval + generation)
├── app.py                     # Streamlit UI
├── evaluate.py                # Evaluation script for measuring accuracy
├── eval_data.json             # Test questions for evaluation
├── evaluation_results.json    # Detailed evaluation metrics (generated)
├── requirements.txt           # Python dependencies
├── products.index             # FAISS index (generated)
└── texts.json                 # Indexed product texts (generated)
```

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Generate FAISS Embeddings

```bash
python3 embed.py
```

This creates:
- `products.index` - FAISS vector index
- `texts.json` - Product text representations

### 3. Run the Application

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

### 4. (Optional) Run Evaluation

```bash
python3 evaluate.py
```

This will test the RAG system against 15 test questions and generate:
- Console output with metrics summary
- `evaluation_results.json` with detailed results

## Features

### Product Catalog (20 Items):
- Sarees (Pastel, Banarasi, Chiffon)
- Lehengas (Bridal, Velvet)
- Anarkalis
- Indo-Western Gowns
- Jewelry (Polki, Pearl, Jhumka, Oxidized Silver)
- Accessories (Clutches, Dupattas, Shawls)
- Kurta Sets
- Sharara Sets

### AI Capabilities:
- Product recommendations
- Color and style advice
- Jewelry pairing suggestions
- Return policy information
- Pricing details
- Size guidance
- Material information
- Conversation memory (last 4 messages)
- Source attribution for answers

## How It Works

1. **User Query**: User asks about products
2. **Embedding**: Query is embedded using sentence-transformers
3. **Retrieval**: FAISS finds 3 most similar products
4. **Context Building**: Retrieved products + conversation history form context
5. **Generation**: TinyLlama generates natural response with stop sequences
6. **Display**: Styled response shown in chat interface with source attribution

## Example Queries

- "What jewelry goes with a pastel saree?"
- "Do you have bridal lehengas?"
- "Show me something for a wedding guest"
- "What's your return policy?"
- "Do you have this in blue?"
- "What accessories pair well with an anarkali?"

## Technical Details

### Model: TinyLlama 1.1B
- Size: 637MB (Q4_K_M quantized)
- Context: 1024 tokens
- Threads: 6 CPU cores
- Fast inference on CPU

### FAISS Index:
- IndexFlatL2 (L2 distance)
- all-MiniLM-L6-v2 embeddings (384 dims)
- 20 product vectors

### Performance:
- Embedding: ~100ms
- FAISS Search: ~1ms
- TinyLlama Generation: ~2-3 seconds
- Total: ~3 seconds per query

## UI Features

- **Chat Interface**: Natural conversation flow
- **Chat History**: Maintains conversation context (last 4 messages)
- **Source Attribution**: Inline display of retrieved products used for each answer
- **Styled Responses**: Gradient backgrounds, modern design
- **Sidebar**: Information and clear chat button
- **Loading Indicators**: Spinner during generation
- **Responsive**: Works on desktop and mobile

## Customization

### Add More Products:
Edit `data/products.json` and run `python3 embed.py` to regenerate index.

### Adjust Retrieval:
In `rag_chat.py`, change `k=3` to retrieve more/fewer products.

### Modify Prompt:
Edit the prompt template in `rag_chat.py` to change assistant behavior.

### Change Model:
Replace `models/tinyllama.gguf` with another GGUF model and update path in `rag_chat.py`.

## Troubleshooting

### Model Loading Issues:
- Ensure tinyllama.gguf is in `models/` directory
- Check available RAM (model needs ~1GB)

### Slow Performance:
- Reduce `max_tokens` in rag_chat.py
- Use smaller context window
- Reduce number of CPU threads

### Empty Responses:
- Check FAISS index exists (`products.index`)
- Verify `texts.json` has content
- Re-run `embed.py`

### AI Asking Questions:
- If the AI asks questions instead of answering, check the prompt in `rag_chat.py`
- Ensure stop sequences are properly configured
- Verify the prompt includes "do NOT ask questions" rule

## Evaluation & Metrics

The system includes a comprehensive evaluation framework to measure accuracy:

### Evaluation Metrics:
- **Retrieval Precision**: How many retrieved products are relevant (Current: 13.3%)
- **Retrieval Recall**: How many relevant products are retrieved (Current: 14.4%)
- **F1 Score**: Harmonic mean of precision and recall (Current: 13.9%)
- **Keyword Match**: Expected keywords found in answers (Current: 59.4%)
- **Semantic Similarity**: Semantic relevance using embeddings (Current: 47.8%)
- **Response Time**: Average latency per query (Current: 3.30s)
- **Unwanted Questions**: Percentage of responses asking questions (Current: 13.3%)

### Running Evaluation:
```bash
python3 evaluate.py
```

### Evaluation Dataset:
15 test questions covering:
- Jewelry/accessory pairing
- Product search by name
- Occasion-based recommendations
- Policy questions
- Color/material/style searches
- Price filtering

### Results Analysis:
- **Best Performance**: Policy questions (100%), color search (50% recall)
- **Needs Improvement**: Occasion-based queries, jewelry pairing, price search
- View detailed results in `evaluation_results.json`

## Future Improvements

- [ ] Improve retrieval accuracy (better embeddings or hybrid search)
- [ ] Add product images
- [ ] Implement filters (price, category, color)
- [x] Multi-turn conversation memory (implemented)
- [ ] User preferences tracking
- [ ] Shopping cart integration
- [ ] Order history
- [ ] Larger model for better responses
- [ ] GPU acceleration
- [x] Evaluation metrics (implemented)

## Credits

- **Streamlit**: UI framework
- **FAISS**: Meta AI's similarity search
- **TinyLlama**: Compact 1.1B LLM
- **llama.cpp**: Efficient C++ inference
- **Sentence Transformers**: Embedding models

---

Built with Claude Code
