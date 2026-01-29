import os
from langchain_community.document_loaders import DirectoryLoader, TextLoader
try:
    from langchain_text_splitters import RecursiveCharacterTextSplitter
except ImportError:
    from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain_community.embeddings import FakeEmbeddings # For testing without API Key

class RAGEngine:
    def __init__(self, use_fake_embeddings=True):
        self.vector_store_path = "faiss_index"
        self.use_fake_embeddings = use_fake_embeddings
        
        if self.use_fake_embeddings:
            self.embeddings = FakeEmbeddings(size=1536)
        else:
            # Requires OPENAI_API_KEY environment variable
            self.embeddings = OpenAIEmbeddings()
            
        self.vector_store = None

    def load_documents(self, directory_path):
        """
        Loads documents from a directory.
        """
        if not os.path.exists(directory_path):
             return []
        
        loader = DirectoryLoader(directory_path, glob="**/*.md", loader_cls=TextLoader)
        documents = loader.load()
        return documents

    def build_index(self, directory_path):
        """
        Builds and saves the FAISS index.
        """
        docs = self.load_documents(directory_path)
        if not docs:
            print("No documents found for RAG.")
            return

        text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
        chunks = text_splitter.split_documents(docs)

        self.vector_store = FAISS.from_documents(chunks, self.embeddings)
        self.vector_store.save_local(self.vector_store_path)
        print("RAG Index built successfully.")

    def load_index(self):
        """
        Loads the FAISS index from disk.
        """
        if os.path.exists(self.vector_store_path):
            self.vector_store = FAISS.load_local(self.vector_store_path, self.embeddings, allow_dangerous_deserialization=True)
            return True
        return False

    def retrieve(self, query, k=3):
        """
        Retrieves relevant documents for a query.
        """
        if not self.vector_store:
            loaded = self.load_index()
            if not loaded:
                return []
        
        docs = self.vector_store.similarity_search(query, k=k)
        return [doc.page_content for doc in docs]
