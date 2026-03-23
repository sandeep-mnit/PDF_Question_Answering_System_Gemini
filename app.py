import streamlit as st
from PyPDF2 import PdfReader
import os
from langchain_google_genai import GoogleGenerativeAIEmbeddings
import google.generativeai as genai
from langchain_google_genai import ChatGoogleGenerativeAI

# from langchain.text_splitter import RecursiveCharacterTextSplitter
# from langchain.vectorstores import FAISS
# from langchain.chains.question_answering import load_qa_chain
# from langchain.promts import PromtTemplate

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_classic.chains import RetrievalQA
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv


load_dotenv()

# configure gemini, set API key
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# To check available Gemini models
# for m in genai.list_models():
#     print(f"Model: {m.name}")
#     print(f"Methods: {', '.join(m.supported_generation_methods)}\n")


# convert pdf file into text
def get_pdf_text(pdf_docs):
    text = ""
    for pdf in pdf_docs:
        pdf_reader = PdfReader(pdf)
        for page in pdf_reader.pages:
            text+= page.extract_text()
    return text

# convert text into chunks of text
def get_text_chunks(text):
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1500, chunk_overlap=150)
    chunks = text_splitter.split_text(text)
    return chunks
        
# take the text chunks and convert into embeddings and store it in local
def get_vector_store(text_chunks):
    # use this model for embedding
    embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
    # take the chunks and use the above embeddings to embed the chunks
    vector_store = FAISS.from_texts(text_chunks,embedding=embeddings)
    vector_store.save_local("faiss_index")
    return vector_store
    
# load the model, create template and get the chain
def get_conversational_chain(vectorstore):
    # we are asking the llm to behave like this
    prompt_template="""
    Answer the question as detailed as possible from the provided context, make sure to provide all the details, if the answer is not in
    provided context just say, "answer is not available in the context", don't provide the wrong answer\n\n
    Context:\n {context}?\n
    Question:\n{question}\n
    Answer
    """
    # model = ChatGoogleGenerativeAI(model="gemini-1.5-pro",temperature=0.3)
    model = ChatGoogleGenerativeAI(
        model="models/gemini-2.5-pro",
        # model_kwargs={"api_version": "v1"},
        temperature=0.3
    )
    # prompt = PromptTemplate(template=prompt_template, input_variables=["context","question"])
    prompt = PromptTemplate(
        template=prompt_template,
        input_variables=["context", "query"]
    )
    # chain = load_qa_chain(model,chain_type="stuff",prompt=prompt)
    retriever = vectorstore.as_retriever()
    chain = RetrievalQA.from_chain_type(
        llm = model,
        chain_type = "stuff",
        retriever = retriever,
        chain_type_kwargs = {"prompt": prompt}
    )
    return chain


def user_input(user_question):
    embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")

    new_db = FAISS.load_local(
        "faiss_index",
        embeddings,
        allow_dangerous_deserialization=True
    )
    chain = get_conversational_chain(new_db)

    response = chain({"query": user_question})
    st.write("Reply:", response["result"])
    
# def user_input(user_question):
#     embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
#     new_db = FAISS.load_local("faiss_index",embeddings)
#     docs = new_db.similarity_search(user_question)
    
#     chain = get_conversational_chain(new_db)   
#     response = chain(
#         {"input_documents":docs, "question":user_question},
#         return_only_outputs=True
#     )
#     print(response)
#     st.write("Reply: ", response["output_text"])

def main():
    st.set_page_config("Chat PDF")
    st.header("Chat with PDF using Gemini ")
    
    user_question=st.text_input("Ask a question from the PDF files")
    
    if user_question:
        user_input(user_question)
    with st.sidebar:
        st.title("Menu")
        # pdf_docs = st.file_uploader("Upload your PDF files and click on the submit to proceed")
        pdf_docs = st.file_uploader(
            "Upload your PDF files and click on the submit to proceed",
            accept_multiple_files=True
        )
        if st.button("Submit & Process"):
            with st.spinner("Processing..."):
                if pdf_docs:
                    raw_text = get_pdf_text(pdf_docs)
                    text_chunks = get_text_chunks(raw_text)
                    get_vector_store(text_chunks)
                    st.success("Done")
                else:
                    st.warning("Please upload PDF files")


if __name__ == "__main__":
    main()
                
