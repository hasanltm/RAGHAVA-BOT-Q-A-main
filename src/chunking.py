from langchain_text_splitters import RecursiveCharacterTextSplitter, CharacterTextSplitter
from langchain_experimental.text_splitter import SemanticChunker
from langchain_huggingface import HuggingFaceEmbeddings

class chunker:
    def __init__(self,documents):
        self.documents=documents

    def recursive_overlap(self):
        splitter=RecursiveCharacterTextSplitter(chunk_size=1000,chunk_overlap=100)
        chunks=splitter.split_documents(self.documents)
        print("Recursive chunks created")
        return chunks
    
    def sementic_chunk(self):
        embedding=HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
        splitter=SemanticChunker(
            embeddings=embedding,
            breakpoint_threshold_type="percentile"
        )
        chunks=splitter.split_documents(self.documents)
        print("Sementic Chunks created")
        return chunks
    
    def para_chunk(self):
        splitter=CharacterTextSplitter(separator="\n\n",chunk_size=4000,chunk_overlap=0)
        chunks=splitter.split_documents(self.documents)
        print("Para chunks created")
        return chunks
    
    def fixed_chunk(self):
        splitter=CharacterTextSplitter(chunk_size=1000)
        chunks=splitter.split_documents(self.documents)
        print("Fixed size chunks created")
        return chunks
