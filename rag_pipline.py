from dotenv import load_dotenv
from langchain_community.embeddings import HuggingFaceBgeEmbeddings
from langchain_openai import ChatOpenAI
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.prompts import PromptTemplate
from langchain_text_splitters import RecursiveCharacterTextSplitter
import os
from langchain_community.vectorstores import Chroma
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

def build_pipeline(pdf_path:str):

    llm = ChatOpenAI(
    model = os.getenv("OPENAI_MODEL_NAME"),
    temperature=0
    )

    #load pdf
    loader = PyPDFLoader(pdf_path)
    docs = loader.load()

    #Split text
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = splitter.split_documents(docs)

    #Embendings
    embending = HuggingFaceBgeEmbeddings(model_name="BAAI/bge-small-en")


    #Store vectors
    vectorstore = Chroma.from_documents(chunks,embending)



    #Search
    context = vectorstore.as_retriever(search_kwargs={"k":3})

    prompt = PromptTemplate.from_template(
    """
    context : {context}
    query : {query}

    
    Answer:
    """

    )

    #ontext = "\n".join(doc.page_content  for doc in reults)
    chain =({ "context" :context, "query":RunnablePassthrough()} |prompt| llm | StrOutputParser())
    return chain