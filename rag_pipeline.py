import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.document_loaders import TextLoader, PyPDFLoader # Added PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

def prepare_free_vector_store(file_path):
    # 1. Smart Loading: Check file extension
    if file_path.endswith('.pdf'):
        loader = PyPDFLoader(file_path)
        print(f"--- Loading PDF: {file_path} ---")
    else:
        loader = TextLoader(file_path)
        print(f"--- Loading Text File: {file_path} ---")
        
    docs = loader.load()
    
    # 2. Split into chunks
    # For PDFs, 1000 characters is usually better to capture context across pages
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    chunks = splitter.split_documents(docs)
    
    # 3. LOCAL Embeddings
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    
    vectorstore = FAISS.from_documents(chunks, embeddings)
    return vectorstore

def get_free_response(query, vectorstore):
    # 4. Search local FAISS
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3}) # Get top 3 chunks
    relevant_docs = retriever.invoke(query)
    context = "\n\n".join([doc.page_content for doc in relevant_docs])

    # 5. Groq LLM (The Free Brain)
    llm = ChatGroq(
        temperature=0, 
        model_name="llama-3.3-70b-versatile",
        groq_api_key=os.getenv("GROQ_API_KEY")
    )

    prompt = ChatPromptTemplate.from_template("""
    Answer the question based ONLY on the context provided. 
    If the answer is not in the context, say "I don't have enough information in the file."
    
    Context: {context}
    
    Question: {question}
    """)
    
    chain = prompt | llm
    response = chain.invoke({"context": context, "question": query})
    return response.content