from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

def load_and_chop_pdf(file_path):
    print(f"Reading the PDF from: {file_path}...")
    loader = PyPDFLoader(file_path)
    pages = loader.load()
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    print("Chopping the document into bite-sized pieces...")
    chopped_pieces = text_splitter.split_documents(pages)
    
    print(f"Success! Chopped into {len(chopped_pieces)} pieces.")
    return chopped_pieces