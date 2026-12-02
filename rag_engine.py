import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

load_dotenv()


def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)


def process_pdf(file_path: str):
    """فایل PDF را می‌خواند، تکه می‌کند و در دیتابیس برداری ذخیره می‌کند."""
    loader = PyPDFLoader(file_path)
    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000, chunk_overlap=200
    )
    splits = splitter.split_documents(docs)

    if not splits:
        raise ValueError(
            "هیچ متنی در این PDF پیدا نشد! احتمالاً فایل شما اسکن‌شده (تصویری) است. لطفاً یک PDF متنی آپلود کنید."
        )

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
    )
    vectorstore = FAISS.from_documents(documents=splits, embedding=embeddings)
    return vectorstore.as_retriever(search_kwargs={"k": 3})


def ask_question(retriever, question: str) -> str:
    """بر اساس قطعات مرتبط پیدا شده، به سوال کاربر پاسخ می‌دهد."""
    groq_key = os.getenv("GROQ_API_KEY")
    if not groq_key:
        raise ValueError(
            "کلید GROQ_API_KEY در فایل .env پیدا نشد! مطمئن شوید فایل .env ذخیره شده است.")

    chat_model = ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0.3,
        api_key=groq_key,
    )

    template = (
        "تو یک دستیار مطالعه دقیق هستی. فقط بر اساس متن زیر به سوال پاسخ بده. "
        "اگر پاسخ در متن نبود، بگو در این سند اطلاعاتی در این مورد وجود ندارد.\n\n"
        "{context}\n\n"
        "سوال: {question}"
    )
    prompt = ChatPromptTemplate.from_template(template)

    rag_chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | chat_model
        | StrOutputParser()
    )

    return rag_chain.invoke(question)
