import streamlit as st
from mistralai import Mistral, UserMessage, SystemMessage, AssistantMessage

# Initialize Mistral AI client
api_key = "t8D9FaLjfluImZ7qAZ7EWPd3D5TxhBen"
client = Mistral(api_key=api_key)

# Set page configuration
st.set_page_config(
    page_title="Banking Bot",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stChatMessage {
        border-radius: 10px;
        padding: 1rem;
    }
    </style>
    """, unsafe_allow_html=True)

# Application title
st.title("🏦 Banking Bot Assistant")
st.markdown("---")
st.markdown("*Powered by Mistral AI - Your intelligent banking assistant*")

# Sidebar information
with st.sidebar:
    st.header("📋 About")
    st.info("""
    This Banking Bot is an AI-powered assistant that can help you with:
    - Account inquiries
    - Transaction information
    - Loan calculations
    - Banking services explanation
    - Financial advice (general information)
    - Account management guidance
    """)
    
    st.header("⚙️ Settings")
    temperature = st.slider("Temperature (Creativity):", 0.0, 1.0, 0.7)

# Initialize session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
user_input = st.chat_input("Ask me anything about banking services...")

if user_input:
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": user_input})
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(user_input)
    
    # Prepare system message for banking context
    system_message = """You are an expert banking assistant. You provide helpful, accurate, and professional advice about banking services, 
    financial products, account management, and general financial guidance. Always maintain a professional tone and be clear and concise in your responses. 
    If the query is outside banking scope, politely redirect the conversation back to banking topics."""
    
    # Prepare messages for API call
    messages_for_api = [SystemMessage(content=system_message)]
    
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            messages_for_api.append(UserMessage(content=msg["content"]))
        elif msg["role"] == "assistant":
            messages_for_api.append(AssistantMessage(content=msg["content"]))
    
    # Get response from Mistral AI
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        
        try:
            response = client.chat.complete(
                model="mistral-large-latest",
                messages=messages_for_api,
                temperature=temperature,
                max_tokens=1024
            )
            
            assistant_message = response.choices[0].message.content
            message_placeholder.markdown(assistant_message)
            
            # Add assistant message to chat history
            st.session_state.messages.append({
                "role": "assistant",
                "content": assistant_message
            })
            
        except Exception as e:
            error_message = f"⚠️ Error: Unable to connect to Mistral AI API. {str(e)}"
            message_placeholder.markdown(error_message)
            st.error(error_message)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: gray; font-size: 0.9rem;">
    <p>Banking Bot v1.0 | Powered by Mistral AI | © 2026</p>
    <p><small>Disclaimer: This bot provides general banking information only and is not a substitute for professional financial advice.</small></p>
</div>
""", unsafe_allow_html=True)
