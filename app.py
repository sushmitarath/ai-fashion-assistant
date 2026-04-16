import streamlit as st
from rag_chat import generate_answer

# Page config
st.set_page_config(
    page_title="AI Fashion Assistant",
    page_icon="🛍️",
    layout="wide"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        background: linear-gradient(90deg, #FF6B9D, #C06C84);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        padding: 1rem;
    }
    .subtitle {
        text-align: center;
        color: #666;
        font-size: 1.2rem;
        margin-bottom: 2rem;
    }
    .stTextInput > div > div > input {
        border-radius: 20px;
        border: 2px solid #FF6B9D;
        padding: 15px;
        font-size: 1.1rem;
    }
    .assistant-response {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 2rem;
        border-radius: 15px;
        margin-top: 1.5rem;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .product-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #FF6B9D;
        margin: 1rem 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="main-header">🛍️ AI Fashion Assistant</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Your Personal Luxury Indian Fashion Consultant</div>', unsafe_allow_html=True)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask about our luxury collection..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate assistant response with conversation context
    with st.chat_message("assistant"):
        with st.spinner("Finding the perfect recommendation..."):
            result = generate_answer(prompt, st.session_state.messages)

            # Display the answer
            st.markdown(result["answer"])

            # Display sources inline as small text
            st.markdown("---")
            st.caption("📦 **Sources:** " + " | ".join([f"{i+1}. {s[:60]}..." if len(s) > 60 else f"{i+1}. {s}" for i, s in enumerate(result["sources"])]))

    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": result["answer"]})

# Sidebar with info
with st.sidebar:
    st.header("💎 About")
    st.markdown("""
    Our AI Fashion Assistant uses:
    - **FAISS** for fast product search
    - **TinyLlama** for intelligent responses
    - **RAG** (Retrieval Augmented Generation)

    Ask me about:
    - Product recommendations
    - Color and style advice
    - Jewelry pairing
    - Return policies
    - Pricing information
    """)

    if st.button("Clear Chat History"):
        st.session_state.messages = []
        st.rerun()