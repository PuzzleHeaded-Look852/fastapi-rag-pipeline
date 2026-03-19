import os
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_pinecone import PineconeVectorStore

def put_pieces_in_cabinet(chopped_pieces):
    print("Waking up the Translator...")
    translator = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    index_name = "b2b-agent"
    
    print("Translating pieces and shoving them into the Pinecone cabinet... this might take a minute!")
    
    PineconeVectorStore.from_documents(
        documents=chopped_pieces,
        embedding=translator,
        index_name=index_name
    )
    
    print("All done! The cabinet is full.")
    return True