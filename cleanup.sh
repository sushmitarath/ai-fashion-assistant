#!/bin/bash

# Cleanup Script - Remove redundant fine-tuning files and keep only AI Shopping Agent

echo "🧹 Cleanup Script for AI Shopping Agent"
echo "========================================"
echo ""
echo "This will remove old fine-tuning experiments and keep only the shopping agent files."
echo ""

# List what will be removed
echo "Files and directories to be removed:"
echo ""
echo "Old Fine-tuning Scripts:"
echo "  - finetune.py"
echo "  - finetune_lora.py"
echo "  - train_chatbot.py"
echo "  - test.py"
echo "  - test_lora.py"
echo "  - chat.py"
echo "  - data.json"
echo "  - chat_data.json"
echo ""
echo "Old Model Directories (~500MB+):"
echo "  - fine-tuned-model/"
echo "  - lora-adapter/"
echo "  - lora-results/"
echo "  - chatbot/"
echo "  - chatbot-lora/"
echo "  - results/"
echo ""
echo "Files that will be KEPT:"
echo "  - app.py"
echo "  - rag_chat.py"
echo "  - embed.py"
echo "  - evaluate.py"
echo "  - eval_data.json"
echo "  - evaluation_results.json"
echo "  - data/products.json"
echo "  - models/tinyllama.gguf"
echo "  - products.index"
echo "  - texts.json"
echo "  - requirements.txt"
echo "  - README_SHOPPING_AGENT.md"
echo "  - run_shopping_agent.sh"
echo ""

# Ask for confirmation
read -p "Do you want to proceed with cleanup? (yes/no): " confirm

if [ "$confirm" != "yes" ]; then
    echo "Cleanup cancelled."
    exit 0
fi

echo ""
echo "Starting cleanup..."
echo ""

# Remove old fine-tuning scripts
echo "Removing old fine-tuning scripts..."
rm -f finetune.py
rm -f finetune_lora.py
rm -f train_chatbot.py
rm -f test.py
rm -f test_lora.py
rm -f chat.py
rm -f data.json
rm -f chat_data.json

# Remove old model directories
echo "Removing old model directories..."
rm -rf fine-tuned-model/
rm -rf lora-adapter/
rm -rf lora-results/
rm -rf chatbot/
rm -rf chatbot-lora/
rm -rf results/

# Check disk space freed
echo ""
echo "✅ Cleanup complete!"
echo ""
echo "Remaining files:"
ls -lh | grep -E "^-" | awk '{print "  - " $9 " (" $5 ")"}'
echo ""
echo "Remaining directories:"
ls -lh | grep -E "^d" | grep -v "total" | awk '{print "  - " $9 "/"}'
echo ""
echo "🎉 Your project is now clean and contains only the AI Shopping Agent!"
