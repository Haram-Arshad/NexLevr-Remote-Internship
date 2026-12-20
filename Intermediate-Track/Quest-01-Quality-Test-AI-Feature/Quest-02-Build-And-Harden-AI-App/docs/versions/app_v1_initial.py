import streamlit as st

from chatbot_v1_initial import get_response

st.set_page_config(page_title="NovaStore Support Bot", page_icon="🛒")
st.title("🛒 NovaStore Support Bot")
st.caption("Ask me about shipping, returns, refunds, and customer support.")

# Streamlit re-runs this file on every interaction,
# so we keep the chat history in session_state (the app's short-term memory).
if "messages" not in st.session_state:
    st.session_state.messages = []

# Redraw all earlier messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# The text box at the bottom of the page
user_input = st.chat_input("Type your question here...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            answer = get_response(user_input)
        st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})