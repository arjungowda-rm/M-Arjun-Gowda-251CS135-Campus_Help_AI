
#stage 4 
#buildin the demo application using streamlit 

import streamlit as st
import requests
st.set_page_config(page_title="CampusHelp AI",page_icon="🦿",layout="wide")
#adding background color
st.markdown(
    """
    <style>
    .stApp {
        background-color: #0E1117;
    }
    </style>
    """,
    unsafe_allow_html=True
)
st.title("CampusHelp AI")
st.caption("I am NITK's AI assistant. I can help you with your queries related to the campus or anything in general.(Powered by Ollama API). ")
search_mode = st.selectbox(
    "Search Mode",
    ["none", "keyword", "semantic", "hybrid"]
)
with st.sidebar:
    st.title("🎓 CampusHelp AI")
    st.markdown("---")
    st.subheader("About")
    st.write(
        """
        CampusHelp AI answers questions using:
        • BM25 Keyword Search
        • Semantic Search
        • Hybrid Search (RRF)
        • Ollama + Llama 3.2

        this project is M Arjun Gowda's submission for ACM VectorForge's selection process.
        """
    )
    st.markdown("---")
    st.subheader("Current Search Mode")
    st.caption(
        "Choose how documents are retrieved before answering."
    )
query=st.text_area("Ask me anything...")
#asking the question to the backend
if st.button("Ask"):
    payload = {
        "query": query,
        "search_model": search_mode
    }
    response = requests.post(
        "http://localhost:8000/ask",
        json=payload
    )
    result = response.json()
    #showing the answer in the streamlit app
    st.subheader("Answer:")
    st.write(result["answer"])
    #showing the chunks used in the answer
    with st.expander("View Retrieved Sources"):
        for source in result["sources"]:
            st.write(f"Chunk ID: {source['id']}")
            st.write(source["text"])
            st.divider()