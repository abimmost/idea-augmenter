import streamlit as st
from chat_logic import handle_submit

# Page configuration
st.set_page_config(
    page_title="Creative Ideator",
    page_icon="💡",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom CSS for ChatGPT-like interface
st.markdown("""
    <style>
    /* Main container */
    .main {
        background-color: #343541;
    }
    
    /* Hide default Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Chat container */
    .chat-container {
        display: flex;
        flex-direction: column;
        gap: 1rem;
        padding: 1rem 0;
    }
    
    /* Message bubbles */
    .user-message {
        background-color: #343541;
        color: #ECECF1;
        padding: 1rem 1.5rem;
        border-radius: 8px;
        margin: 0.5rem 0;
        border-left: 3px solid #10A37F;
    }
    
    .assistant-message {
        background-color: #444654;
        color: #ECECF1;
        padding: 1rem 1.5rem;
        border-radius: 8px;
        margin: 0.5rem 0;
        border-left: 3px solid #9B59B6;
        white-space: pre-wrap;
    }
    
    .message-label {
        font-weight: bold;
        color: #10A37F;
        margin-bottom: 0.5rem;
        font-size: 0.9rem;
    }
    
    .assistant-label {
        color: #9B59B6;
    }
    
    /* Header */
    .app-header {
        text-align: center;
        padding: 2rem 0 1rem 0;
        border-bottom: 1px solid #444654;
        margin-bottom: 2rem;
    }
    
    .app-title {
        font-size: 2.5rem;
        font-weight: bold;
        color: #10A37F;
        margin: 0;
    }
    
    .app-subtitle {
        font-size: 1rem;
        color: #ECECF1;
        margin-top: 0.5rem;
    }
    
    /* Input area */
    .stTextArea textarea {
        background-color: #40414F;
        color: #ECECF1;
        border: 1px solid #565869;
        border-radius: 8px;
        font-size: 1rem;
    }
    
    .stTextArea textarea:focus {
        border-color: #10A37F;
        box-shadow: 0 0 0 1px #10A37F;
    }
    
    /* Buttons */
    .stButton button {
        background-color: #10A37F;
        color: white;
        border: none;
        border-radius: 6px;
        padding: 0.5rem 2rem;
        font-weight: 600;
        width: 100%;
        transition: background-color 0.3s;
    }
    
    .stButton button:hover {
        background-color: #0D8C6B;
    }
    
    /* Empty state */
    .empty-state {
        text-align: center;
        padding: 3rem 1rem;
        color: #8E8EA0;
    }
    
    .empty-state-icon {
        font-size: 4rem;
        margin-bottom: 1rem;
    }
    
    .empty-state-text {
        font-size: 1.2rem;
        margin-bottom: 0.5rem;
    }
    
    .empty-state-hint {
        font-size: 0.9rem;
        color: #6B6B7B;
    }
    
    /* Scrollable chat area */
    .chat-messages {
        max-height: 500px;
        overflow-y: auto;
        padding-right: 1rem;
    }
    
    /* Clear chat button */
    .clear-button {
        text-align: center;
        margin-top: 1rem;
    }
    </style>
""", unsafe_allow_html=True)


def initialize_session_state():
    """Initialize session state variables to prevent double-click issues."""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "user_input" not in st.session_state:
        st.session_state.user_input = ""
    if "processing" not in st.session_state:
        st.session_state.processing = False


def display_header():
    """Display the app header."""
    st.markdown("""
        <div class="app-header">
            <h1 class="app-title">💡 Creative Ideator</h1>
            <p class="app-subtitle">Transform your simple ideas into creative, professional concepts</p>
        </div>
    """, unsafe_allow_html=True)


def display_messages():
    """Display all messages in the chat history."""
    if not st.session_state.messages:
        # Empty state
        st.markdown("""
            <div class="empty-state">
                <div class="empty-state-icon">💭</div>
                <div class="empty-state-text">Ready to amplify your ideas?</div>
                <div class="empty-state-hint">Enter a simple idea below and I'll transform it into 3 creative, professional options</div>
            </div>
        """, unsafe_allow_html=True)
    else:
        # Display chat messages
        st.markdown('<div class="chat-messages">', unsafe_allow_html=True)
        for message in st.session_state.messages:
            if message["role"] == "user":
                st.markdown(f"""
                    <div class="user-message">
                        <div class="message-label">💬 You</div>
                        <div>{message["content"]}</div>
                    </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                    <div class="assistant-message">
                        <div class="message-label assistant-label">✨ Creative Ideator</div>
                        <div>{message["content"]}</div>
                    </div>
                """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)


def handle_user_input():
    """Handle user input submission - prevents double-click issues."""
    if st.session_state.processing:
        return
    
    user_text = st.session_state.user_input_box
    
    if user_text and user_text.strip():
        # Set processing flag to prevent double submissions
        st.session_state.processing = True
        
        # Add user message to chat
        st.session_state.messages.append({
            "role": "user",
            "content": user_text
        })
        
        # Get AI response
        with st.spinner("✨ Generating creative ideas..."):
            response = handle_submit(user_text)
        
        # Add assistant response to chat
        st.session_state.messages.append({
            "role": "assistant",
            "content": response
        })
        
        # Clear input and reset processing flag
        st.session_state.user_input = ""
        st.session_state.processing = False


def clear_chat():
    """Clear the chat history."""
    st.session_state.messages = []
    st.session_state.user_input = ""
    st.session_state.processing = False


def main():
    """Main application function."""
    # Initialize session state
    initialize_session_state()
    
    # Display header
    display_header()
    
    # Display chat messages
    display_messages()
    
    # Input area
    st.markdown("---")
    
    col1, col2 = st.columns([4, 1])
    
    with col1:
        st.text_area(
            "Enter your idea:",
            key="user_input_box",
            height=100,
            placeholder="e.g., An app for tracking daily habits...",
            label_visibility="collapsed",
            value=st.session_state.user_input,
            disabled=st.session_state.processing
        )
    
    with col2:
        st.write("")  # Spacing
        st.write("")  # Spacing
        submit_button = st.button(
            "🚀 Submit",
            on_click=handle_user_input,
            disabled=st.session_state.processing,
            use_container_width=True
        )
    
    # Clear chat button
    if st.session_state.messages:
        st.markdown('<div class="clear-button">', unsafe_allow_html=True)
        if st.button("🗑️ Clear Chat", use_container_width=False):
            clear_chat()
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Instructions
    if not st.session_state.messages:
        st.markdown("---")
        st.markdown("""
            **How it works:**
            1. Enter a simple idea in the text box above
            2. Click Submit or press Ctrl+Enter
            3. Receive 3 creative, professional variations of your idea
            4. Each option includes a project name, description, and keywords
        """)


if __name__ == "__main__":
    main()
