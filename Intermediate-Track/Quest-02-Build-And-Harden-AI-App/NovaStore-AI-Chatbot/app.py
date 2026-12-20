import streamlit as st

from chatbot import FALLBACK_MESSAGE, get_response

st.set_page_config(page_title="NovaStore Support Bot", page_icon="🛒")
st.title("🛒 NovaStore Support Bot")
st.caption("Ask me about shipping, returns, refunds, and customer support.")

# Streamlit re-runs this file on every interaction,
# so we keep the chat history in session_state (the app's short-term memory).
if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.subheader("About this bot")
    st.write(
        "I answer questions about NovaStore shipping, returns, refunds and support. "
        "I cannot see your account, orders, tracking or payments."
    )
    if st.button("Clear chat"):
        st.session_state.messages = []
        st.rerun()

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
            try:
                answer = get_response(user_input)
            except Exception as error:  # last safety net: the page must never show a crash
                print(f"[NovaStore app] Unexpected error: {error}", flush=True)
                answer = FALLBACK_MESSAGE
        st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})