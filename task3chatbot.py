import streamlit as st

# Use st.container to organize the chat messages
chat_container = st.container()

# Set a title for the app
st.title("Simple Echo Chatbot")

# Initialize chat history in Streamlit's session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display old chat messages from history
with chat_container:
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# Accept user input at the bottom of the page
if prompt := st.chat_input("Say something:"):
    # Add user message to chat history and display it
    st.session_state.messages.append({"role": "user", "content": prompt})
    with chat_container:
        with st.chat_message("user"):
            st.markdown(prompt)

    # Generate the chatbot's response
    response = f"Hello! You said: {prompt}"
    
    # Display the assistant's response and add it to chat history
    st.session_state.messages.append({"role": "assistant", "content": response})
    with chat_container:
        with st.chat_message("assistant"):
            st.markdown(response)

# Button to clear the chat history
if st.button("Clear Chat History"):
    st.session_state.messages = []
    st.rerun()