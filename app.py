import streamlit as st
from datetime import datetime
from src.agent.orchestrator import AgentOrchestrator
from src.agent.conversation_manager import ConversationManager
from src.database.db_manager import DatabaseManager

# Page configuration
st.set_page_config(
    page_title="GoodFoods Reservation System",
    page_icon="🍽️",
    layout="wide"
)

# Initialize session state
if 'db_manager' not in st.session_state:
    st.session_state.db_manager = DatabaseManager()

if 'orchestrator' not in st.session_state:
    st.session_state.orchestrator = AgentOrchestrator(st.session_state.db_manager)

if 'conversation_manager' not in st.session_state:
    st.session_state.conversation_manager = ConversationManager()

if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []

# Header
st.title("🍽️ GoodFoods Restaurant Reservation System")
st.markdown("### AI-Powered Conversational Booking Assistant")

# Sidebar
with st.sidebar:
    st.header("About")
    st.markdown("""
    **GoodFoods** is an AI-powered reservation system that helps you:
    - 🔍 Search restaurants by cuisine, location, price
    - 📅 Check real-time availability
    - ✅ Make and modify reservations
    - 🎯 Get personalized recommendations
    
    Simply chat with the assistant naturally!
    """)

    st.divider()

    st.header("Quick Actions")
    if st.button("🔄 Clear Conversation"):
        st.session_state.conversation_manager.clear_history()
        st.session_state.chat_history = []
        st.rerun()

    st.divider()

    st.header("Example Queries")
    st.markdown("""
    - "Show me Italian restaurants in Downtown"
    - "I need a table for 4 tonight at 7pm"
    - "Recommend a romantic place for anniversary"
    - "Check availability at restaurant ID 5 for Saturday"
    - "Make a reservation for John Smith, 2 people, tomorrow 8pm"
    """)

# Main chat interface
st.header("Chat with Assistant")

# Display chat history
chat_container = st.container()
with chat_container:
    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# User input
if prompt := st.chat_input("Type your message here..."):
    # Add user message to chat
    st.session_state.chat_history.append({"role": "user", "content": prompt})
    st.session_state.conversation_manager.add_message("user", prompt)

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Get agent response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = st.session_state.orchestrator.process_message(
                prompt,
                st.session_state.conversation_manager.get_history()
            )
            st.markdown(response)

    # Add assistant response to chat
    st.session_state.chat_history.append({"role": "assistant", "content": response})
    st.session_state.conversation_manager.add_message("assistant", response)

# Footer
st.divider()
st.markdown("""
<div style='text-align: center; color: #666;'>
    <small>Powered by LLaMA 3.3 | Built with Streamlit | © 2025 GoodFoods</small>
</div>
""", unsafe_allow_html=True)
