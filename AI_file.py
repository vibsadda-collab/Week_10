import streamlit as st
import google.generativeai as genai


def userGeminiAPI(queryText):
    """Call Gemini API and return the response text."""
    try:
        genai.configure(api_key="ENTER YOUR API 🔑 KEY")
        model = genai.GenerativeModel('gemini-2.0-flash-exp')
        response = model.generate_content(queryText)
        # Extract text from response
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"


# Set up the page for Gemini AI
st.title('Gemini AI')

# Initialize session state for storing messages
if 'messages' not in st.session_state:
    st.session_state.messages = []

# Display previous messages
if len(st.session_state.messages) == 0:
    st.write("Please start your query using the prompt box below")
else:
    for message in st.session_state.messages:
        with st.chat_message(message['role']):
            st.markdown(message['content'])

# Input box for user query
prompt = st.chat_input('Hello, please type your query here!')

if prompt:
    # Add user message to session state
    st.session_state.messages.append({'role': 'user', 'content': prompt})

    # Display user message
    with st.chat_message('user'):
        st.markdown(prompt)

    # Get Gemini AI response
    with st.chat_message('assistant'):
        with st.spinner('Thinking...'):
            response = userGeminiAPI(prompt)
        st.markdown(response)

    # Add assistant response to session state
    st.session_state.messages.append({'role': 'assistant', 'content': response})

    # Rerun to update the chat display
    st.rerun()

# Button to copy the last response
if len(st.session_state.messages) > 0:
    if st.button("Copy Last Response"):
        # Get the last assistant message
        assistant_messages = [msg['content'] for msg in st.session_state.messages if msg['role'] == 'assistant']
        if assistant_messages:
            last_response = assistant_messages[-1]
            st.code(last_response, language=None)
            st.info("Response displayed above - you can select and copy it!")

# Optional: Add a button to clear chat history
if st.button("Clear Chat History"):
    st.session_state.messages = []
    st.rerun()