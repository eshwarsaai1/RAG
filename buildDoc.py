import os
from langchain_community.document_loaders import DirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain.schema.document import Document

from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import FAISS
from langchain_community.embeddings import OllamaEmbeddings
from langchain_ollama import OllamaLLM
from langchain.chains import RetrievalQA

embeddings = OllamaEmbeddings(model="codellama:7b-instruct")
# CHROMA_PATH = "chroma"
DATA_PATH = "data"

def main():

    # Check if the database should be cleared (using the --clear flag).
    # parser = argparse.ArgumentParser()
    # parser.add_argument("--reset", action="store_true", help="Reset the database.")
    # args = parser.parse_args()
    # if args.reset:
    #     print("✨ Clearing Database")
    #     clear_database()

    # Create (or update) the data store.
    documents = load_documents()
    chunks = split_documents(documents)
    print(len(chunks))
    # add_to_chroma(chunks)

    vectorestore=FAISS.from_documents(chunks,embeddings)
    vectorestore.save_local("faiss_wavemaker")
    vectorestore=FAISS.load_local("faiss_wavemaker",embeddings,allow_dangerous_deserialization=True)
    retriver = vectorestore.as_retriever()

    llm = OllamaLLM(model="codellama:7b-instruct")

    # Create the retrieval QA chain
    reg_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriver
    )

    # Query
    query = "How to set a caption property for a label widget in a page with widget name as labelAddress"
    response = reg_chain.invoke(query)
    print(response)


def load_documents():
    loader = DirectoryLoader(DATA_PATH, glob="*.md")
    return loader.load()


def split_documents(documents: list[Document]):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=80,
        length_function=len,
        is_separator_regex=False,
    )
    return text_splitter.split_documents(documents)




if __name__ == "__main__":
    main()