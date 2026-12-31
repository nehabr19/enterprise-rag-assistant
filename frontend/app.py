
import os
import streamlit as st
import requests

API_URL = os.getenv(
    "API_URL",
    "http://127.0.0.1:8000/ask"
)

st.set_page_config(
    page_title="Enterprise Document Assistant",
    page_icon="📚",
    layout="wide"
)

st.title("Enterprise Document Assistant")
st.write("Ask questions about your company documents.")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous conversation
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if message["role"] == "assistant":
            if message.get("sources"):
                with st.expander("View sources"):
                    for source in message["sources"]:
                        st.write(
                            f"File: {source['source']} | "
                            f"Page: {source['page']}"
                        )

            if message.get("response_time") is not None:
                st.caption(
                    f"Response time: "
                    f"{message['response_time']} seconds"
                )

# Chat input
question = st.chat_input(
    "Ask a question about your documents..."
)

if question:

    # Save the current conversation before adding the new question
    chat_history = [
        {
            "role": message["role"],
            "content": message["content"]
        }
        for message in st.session_state.messages
    ]

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner(
            "Searching documents and generating answer..."
        ):
            try:
                response = requests.post(
                    API_URL,
                    json={
                        "question": question,
                        "chat_history": chat_history[-6:]
                    },
                    timeout=120
                )

                response.raise_for_status()
                result = response.json()

                answer = result["answer"]
                sources = result.get("sources", [])
                response_time = result.get(
                    "response_time_seconds"
                )

                st.markdown(answer)

                if sources:
                    with st.expander("View sources"):
                        for source in sources:
                            st.write(
                                f"File: {source['source']} | "
                                f"Page: {source['page']}"
                            )

                if response_time is not None:
                    st.caption(
                        f"Response time: {response_time} seconds"
                    )

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources,
                    "response_time": response_time
                })

            except requests.exceptions.RequestException as error:
                st.error(
                    f"Could not connect to the API: {error}"
                )

            except (KeyError, ValueError) as error:
                st.error(
                    f"Unexpected API response: {error}"
                )
