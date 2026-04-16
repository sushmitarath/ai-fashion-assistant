#!/bin/bash

# AI Shopping Agent Launcher Script

echo "🛍️ AI Shopping Agent - Luxury Fashion Assistant"
echo "================================================"
echo ""

# Check if embeddings exist
if [ ! -f "products.index" ] || [ ! -f "texts.json" ]; then
    echo "⚠️  FAISS embeddings not found. Generating now..."
    python3 embed.py
    echo ""
fi

# Check if model exists
if [ ! -f "models/tinyllama.gguf" ]; then
    echo "❌ TinyLlama model not found!"
    echo "Please download it manually or wait for automatic download..."
    echo ""
fi

echo "🚀 Starting Streamlit app..."
echo "   The app will open in your browser at http://localhost:8501"
echo ""
echo "💡 Try asking:"
echo "   - What jewelry goes with a pastel saree?"
echo "   - Do you have bridal lehengas?"
echo "   - What's your return policy?"
echo ""

# Run Streamlit
streamlit run app.py
