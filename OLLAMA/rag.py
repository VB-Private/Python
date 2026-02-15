import os
from langchain_community.document_loaders import TextLoader
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
# from langchain_ollama import ChatOllama

# Get the directory where this script is located
script_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(script_dir, "Pride_Prejudice.txt")

raw_data = TextLoader(file_path, encoding='utf-8').load()
# print(raw_data)

text_splitter = RecursiveCharacterTextSplitter(chunk_size=300, chunk_overlap=20)
small_documents = text_splitter.split_documents(raw_data)
# print(len(small_documents))
# print(small_documents[0].page_content)

oembed = OllamaEmbeddings(base_url="http://localhost:11434", model="nomic-embed-text")

# Create Chroma vector store from documents
db = Chroma.from_documents(
    documents=small_documents,
    embedding=oembed
    # persist_directory=os.path.join(script_dir, "chroma_db")
) 
query = "Does Bingley have a wife?"
docs = db.similarity_search(query)
# print(len(docs))
# print(docs[0].page_content)

template = """ANSWER THE QUESTION BASED ONLY ON THE FOLLOWING CONTEXT:
    {context}


    QUESTION: {question}
 """
prompt = ChatPromptTemplate.from_template(template)

model = ChatOllama(
    model="llama3.1:latest",
    reasoning= False,
    temperature=0
)

retriever = db.as_retriever()

def format_docs(docs):
    return "/n/n".join([d.page_content for d in docs])

chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | prompt
    | model
    |  StrOutputParser()
)

# print(chain.invoke("What is the name of the scholar in the document?"))
# print(chain.invoke("What is the structure of the library?"))
print(chain.invoke("Does Bingley have a wife?"))
