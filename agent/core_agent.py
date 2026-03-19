import os
from langchain_pinecone import PineconeVectorStore
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate

def ask_the_chef(customer_question: str):
    print(f"Customer asked: {customer_question}")
    translator = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    cabinet = PineconeVectorStore(index_name="b2b-agent", embedding=translator)
    matching_pieces = cabinet.similarity_search(customer_question, k=3)
    context_text = "\n\n".join([doc.page_content for doc in matching_pieces])
    print("Found the relevant info in the cabinet!")
    chef = ChatGroq(
        groq_api_key=os.getenv("GROQ_API_KEY"),
        model_name="llama-3.1-8b-instant" 
    )
    prompt_template = PromptTemplate.from_template(
        "You are a highly intelligent B2B Intelligence Agent.\n"
        "Here is the exact information I found in our filing cabinet:\n"
        "--- \n"
        "{context}\n"
        "--- \n"
        "Based ONLY on the information above, answer this customer question:\n"
        "Question: {question}\n")
    final_prompt = prompt_template.format(context=context_text, question=customer_question)
    print("Chef is thinking...")
    response = chef.invoke(final_prompt)
    
    return {
        "answer": response.content,
        "pieces_of_paper_read": len(matching_pieces)
    }