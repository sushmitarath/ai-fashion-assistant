# AI Fashion Shopping Assistant

A production-ready RAG-powered AI shopping assistant for luxury Indian fashion, built with FAISS, TinyLlama, and Streamlit.

![Python](https://img.shields.io/badge/python-3.8%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

## Overview

This project implements a conversational AI shopping assistant that helps users discover and recommend luxury Indian fashion products. It uses Retrieval Augmented Generation (RAG) with FAISS for fast semantic search and TinyLlama (1.1B) for natural language generation.

### Key Features

- **Semantic Product Search**: FAISS-powered vector search across 20 curated products
- **Natural Conversations**: Context-aware chat with conversation memory
- **Source Attribution**: Transparent product sourcing for each recommendation
- **Real-time Evaluation**: Comprehensive metrics to measure system accuracy
- **100% Local**: No API keys, runs entirely offline on CPU
- **Beautiful UI**: Modern Streamlit interface with gradient styling

## Quick Start

### Prerequisites

- Python 3.8+
- 2GB RAM minimum
- ~1GB disk space

### Installation

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/ai-fashion-assistant.git
cd ai-fashion-assistant

# Install dependencies
pip install -r requirements.txt

# Download TinyLlama model (637MB)
# Place tinyllama.gguf in models/ directory
# Download from: https://huggingface.co/TheBloke/TinyLlama-1.1B-Chat-v1.0-GGUF

# Generate FAISS embeddings
python3 embed.py

# Run the application
streamlit run app.py
```

Visit `http://localhost:8501` to start chatting!

### Alternative: Use the Launcher Script

```bash
chmod +x run_shopping_agent.sh
./run_shopping_agent.sh
```

## Architecture

```
User Query → Embedding (sentence-transformers)
           → FAISS Search (top-3 products)
           → Context Building (products + chat history)
           → TinyLlama Generation (llama.cpp)
           → Streamlit UI (styled response + sources)
```

### Tech Stack

- **Frontend**: Streamlit with custom CSS
- **Vector DB**: FAISS (IndexFlatL2)
- **Embeddings**: sentence-transformers (all-MiniLM-L6-v2)
- **LLM**: TinyLlama 1.1B (GGUF format via llama.cpp)
- **Evaluation**: Custom metrics framework

## Project Structure

```
ai-fashion-assistant/
├── app.py                     # Streamlit UI
├── rag_chat.py                # RAG logic (retrieval + generation)
├── embed.py                   # FAISS index generator
├── evaluate.py                # Evaluation framework
├── eval_data.json             # Test questions
├── data/
│   └── products.json          # Product catalog (20 items)
├── models/
│   └── tinyllama.gguf         # TinyLlama model (download separately)
├── requirements.txt           # Python dependencies
└── README_SHOPPING_AGENT.md   # Detailed documentation
```

## Performance Metrics

Our evaluation framework tests the system across 15 diverse queries:

| Metric | Score |
|--------|-------|
| Retrieval Precision | 13.3% |
| Retrieval Recall | 14.4% |
| Keyword Match | 59.4% |
| Semantic Similarity | 47.8% |
| Response Time | 3.3s |
| Unwanted Questions | 13.3% |

Run evaluation: `python3 evaluate.py`

## Example Queries

Try asking:
- "What jewelry goes with a pastel saree?"
- "Do you have bridal lehengas?"
- "Show me something for a wedding guest"
- "What's your return policy?"
- "I need something in velvet"

## Customization

### Add More Products
Edit `data/products.json` and regenerate embeddings:
```bash
python3 embed.py
```

### Change Number of Retrieved Products
In `rag_chat.py`, modify:
```python
def retrieve(query, k=3):  # Change k value
```

### Use a Different Model
Replace `models/tinyllama.gguf` with any GGUF model and update the path in `rag_chat.py`.

## Evaluation

The system includes a comprehensive evaluation framework with metrics for:
- Retrieval accuracy (precision, recall, F1)
- Answer quality (keyword match, semantic similarity)
- System behavior (response time, unwanted questions)

Results are saved to `evaluation_results.json` with detailed per-query analysis.

## Limitations & Future Work

**Current Limitations:**
- Retrieval accuracy needs improvement (13.3% precision)
- Occasion-based queries underperform
- Limited to 20 products (demo dataset)
- CPU-only inference (~3s per query)

**Roadmap:**
- [ ] Improve retrieval with hybrid search (BM25 + semantic)
- [ ] Add product images and visual search
- [ ] Implement price/category filters
- [ ] GPU acceleration for faster inference
- [ ] Expand to 100+ products
- [ ] User preference tracking

## Contributing

Contributions welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- **Streamlit** - UI framework
- **FAISS** - Meta AI's similarity search
- **TinyLlama** - Compact 1.1B LLM
- **llama.cpp** - Efficient C++ inference
- **Sentence Transformers** - Embedding models

## Citation

If you use this project in your research, please cite:

```bibtex
@software{ai_fashion_assistant,
  title = {AI Fashion Shopping Assistant},
  author = {Your Name},
  year = {2024},
  url = {https://github.com/YOUR_USERNAME/ai-fashion-assistant}
}
```

---

Built with Claude Code | [Detailed Documentation](README_SHOPPING_AGENT.md)
