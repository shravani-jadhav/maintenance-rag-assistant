import streamlit as st
from app.retriever import retrieve_relevant_chunks
from app.generator import generate_answer


# Extra instructions sent to the generator (not used for retrieval)
ANSWER_STYLE = """
Give a detailed answer using only the retrieved documents, in this format:
### Possible causes
### Troubleshooting steps (numbered, with what to check and the expected result)
### Safety precautions
### Preventive maintenance
If the documents do not cover a section, say so instead of guessing.
"""

st.set_page_config(page_title="Maintenance RAG Assistant",
                   page_icon="⚙️", layout="wide")

st.markdown("""
<style>
.block-container { max-width: 960px; padding-top: 3.5rem; }
.hero { background: linear-gradient(135deg, #14283d, #24527a);
        border-radius: 14px; overflow: hidden; margin-bottom: 1.5rem; }
.hero-stripe { height: 8px; background: repeating-linear-gradient(
        -45deg, #f5b301 0 14px, #14283d 14px 28px); }
.hero-body { padding: 1.4rem 1.8rem; }
.hero h1 { color: #fff; font-size: 2rem; margin: 0; padding: 0; }
.hero p { color: #d6e4f0; margin: 0.4rem 0 0; }
[data-testid="stSidebar"] { background: #14283d; }
[data-testid="stSidebar"] * { color: #eef4fa; }
[data-testid="stSidebar"] button { background: transparent; border-color: #f5b301; }
[data-testid="stChatMessage"] { border: 1px solid rgba(128,128,128,0.25);
        border-radius: 12px; padding: 1rem; }
[data-testid="stExpander"] details { border-radius: 10px; border-left: 4px solid #f5b301; }
</style>
<div class="hero">
    <div class="hero-stripe"></div>
    <div class="hero-body">
        <h1>⚙️ Maintenance RAG Assistant</h1>
        <p>Ask questions about motor, conveyor, and sensor maintenance.
        Answers are grounded in the maintenance knowledge base.</p>
    </div>
</div>
""", unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.header("🛠️ Control panel")
    st.button("➕ New chat", use_container_width=True,
              on_click=st.session_state.messages.clear)
    st.subheader("Quick questions")
    picked = None
    for question in [
        "⚡ Why is my motor overheating?",
        "📦 How do I fix a misaligned conveyor belt?",
        "📡 Why is my sensor giving false readings?",
    ]:
        if st.button(question, use_container_width=True):
            picked = question[2:]
    st.divider()
    st.caption("⚠️ Isolate power and follow lockout/tagout before any repair.")


def show_chunks(chunks):
    with st.expander("📚 Sources used"):
        for index, chunk in enumerate(chunks, start=1):
            with st.container(border=True):
                st.markdown(f"**Chunk {index}: {chunk['source']}**")
                st.caption(f"Chunk index: {chunk['chunk_index']} | "
                           f"Cosine distance: {chunk['distance']}")
                st.write(chunk["content"])


query = st.chat_input("Ask a maintenance-related question...") or picked

# Previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if "chunks" in message:
            show_chunks(message["chunks"])

if query:
    st.session_state.messages.append({"role": "user", "content": query})
    with st.chat_message("user"):
        st.markdown(query)

    with st.chat_message("assistant"):
        with st.spinner("Searching knowledge base and generating answer..."):
            try:
                chunks = retrieve_relevant_chunks(query=query, top_k=3)
                answer = generate_answer(
                    query=f"{query}\n{ANSWER_STYLE}",
                    retrieved_chunks=chunks
                )
                st.markdown(answer)
                show_chunks(chunks)
                st.session_state.messages.append(
                    {"role": "assistant", "content": answer, "chunks": chunks}
                )
            except Exception as error:
                st.error("Something went wrong while processing your question. "
                         "Please check the application configuration and try again.")
                st.exception(error)
