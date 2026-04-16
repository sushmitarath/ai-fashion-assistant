# Models Directory

This directory should contain the TinyLlama model file.

## Download TinyLlama Model

The TinyLlama model is too large to be stored in Git (637MB). Please download it separately:

### Option 1: Direct Download from Hugging Face

```bash
cd models/
wget https://huggingface.co/TheBloke/TinyLlama-1.1B-Chat-v1.0-GGUF/resolve/main/tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf -O tinyllama.gguf
```

### Option 2: Using Hugging Face CLI

```bash
pip install huggingface-hub
huggingface-cli download TheBloke/TinyLlama-1.1B-Chat-v1.0-GGUF tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf --local-dir models/ --local-dir-use-symlinks False
mv models/tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf models/tinyllama.gguf
```

### Option 3: Manual Download

1. Visit: https://huggingface.co/TheBloke/TinyLlama-1.1B-Chat-v1.0-GGUF
2. Download: `tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf` (637MB)
3. Rename to: `tinyllama.gguf`
4. Place in this directory

## Model Details

- **Model**: TinyLlama 1.1B Chat v1.0
- **Quantization**: Q4_K_M (4-bit quantized)
- **Size**: 637 MB
- **Context Length**: 2048 tokens
- **Format**: GGUF (for llama.cpp)

## Verify Installation

After downloading, verify the file exists:

```bash
ls -lh models/tinyllama.gguf
```

You should see:
```
-rw-r--r--  1 user  staff   637M  tinyllama.gguf
```

## Alternative Models

You can use other GGUF models by:
1. Placing them in this directory
2. Updating the model path in `rag_chat.py`:
   ```python
   llm = Llama(model_path="models/YOUR_MODEL.gguf", ...)
   ```

### Recommended Alternatives:
- **Llama 2 7B**: Better quality, slower inference
- **Mistral 7B**: Excellent performance/speed balance
- **Phi-2**: Microsoft's 2.7B model, good for CPU

All models should be in GGUF format for llama.cpp compatibility.
