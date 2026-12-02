# 📚 Bilingual RAG PDF Study Assistant

A bilingual (Persian / English) Retrieval-Augmented Generation (RAG) chatbot built with Python, LangChain, FAISS, Groq API, and Streamlit. Users can upload any PDF document and ask context-grounded questions directly from its content.

![Demo Screenshot](demo.png)

---

## ✨ Key Features
- Bilingual Support: Seamlessly processes and answers questions in both Persian (فارسی) and English.
- Context-Grounded Answers: Minimizes LLM hallucinations by strictly answering based on retrieved document chunks.
- Fast Vector Retrieval: Uses FAISS with multilingual Hugging Face embeddings for rapid semantic search.
- Interactive Web UI: Clean, responsive interface built with Streamlit.

---

## 🛠️ Tech Stack
- Language: Python
- Orchestration: LangChain
- Embeddings: Hugging Face (sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2)
- Vector Store: FAISS
- LLM Inference: Groq API (openai/gpt-oss-20b)
- Frontend UI: Streamlit

---

## 📂 Project Structure

pdf-study-assistant/
├── app.py              # Streamlit web interface & chat state management
├── rag_engine.py       # PDF loading, chunking, FAISS indexing & Groq QA chain
├── requirements.txt    # Project dependencies
├── demo.png            # Application UI preview
└── .env.example        # Environment variable template
---

## 🧠 How the RAG Pipeline Works (rag_engine.py)

Below is the core architecture showing how documents are embedded into FAISS and queried using Groq:

from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_groq import ChatGroq
from langchain.chains import RetrievalQA

# 1. Initialize Multilingual Embeddings (Supports Persian & English)
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
)

# 2. Build FAISS Vector Store from Document Chunks
vectorstore = FAISS.from_documents(documents, embeddings)

# 3. Configure Groq LLM & Retrieval Chain
llm = ChatGroq(model_name="openai/gpt-oss-20b", temperature=0.2)
qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",
    retriever=vectorstore.as_retriever(search_kwargs={"k": 3}),
)
---

## 🚀 Getting Started

### 1. Clone the Repository
git clone [https://github.com/ananexa/pdf-study-assistant.git](https://github.com/ananexa/pdf-study-assistant.git)
cd pdf-study-assistant
### 2. Install Dependencies
pip install -r requirements.txt
### 3. Configure Environment Variables
Create a .env file in the root directory and add your Groq API key:
GROQ_API_KEY=your_groq_api_key_here
### 4. Run the Application
streamlit run app.py