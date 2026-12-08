import logging
import os
from dotenv import load_dotenv
import chromadb
from chromadb.config import Settings
from groq import Groq

# --- THE FIX ---
# This disables the noisy ChromaDB telemetry logger
logging.getLogger("chromadb").setLevel(logging.ERROR)
os.environ["CHROMA_TELEMETRY_ENABLED"] = "FALSE"

load_dotenv()
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))



load_dotenv()
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# ==========================================
# PART 1: THE KNOWLEDGE BASE
# ==========================================
print("1. Setting up the Knowledge Base...")

# Initialize ChromaDB with telemetry disabled
chroma_client = chromadb.Client(Settings(anonymized_telemetry=False))
collection = chroma_client.create_collection(name="support_kb")

# Add past solutions
collection.add(
    documents=[
        "If a customer is angry about a late delivery, offer them a 20% discount on their next order.",
        "If a customer cannot log in, ask them to reset their password via the 'Forgot Password' link.",
        "If a customer wants a refund, check if it is within 30 days. If yes, approve it immediately."
    ],
    ids=["rule1", "rule2", "rule3"]
)
print("Knowledge Base Ready.\n")

# ==========================================
# PART 2: THE TOOL (Retrieval)
# ==========================================
def search_knowledge_base(query):
    """Searches the vector database for the most relevant past solution."""
    results = collection.query(
        query_texts=[query],
        n_results=1 
    )
    return results['documents'][0][0]

# ==========================================
# PART 3: THE HARNESS (The Agent)
# ==========================================
def handle_customer_issue(new_issue):
    print(f"New Customer Issue: '{new_issue}'\n")
    
    # Step A: Use the Tool to search the Knowledge Base
    print("Agent is searching the Knowledge Base...")
    past_solution = search_knowledge_base(new_issue)
    print(f"Found Past Solution: {past_solution}\n")
    
    # Step B: Use the LLM to generate a polite response
    print("Agent is generating the final response...")
    response = groq_client.chat.completions.create(
        messages=[
            {"role": "system", "content": "You are a helpful customer support agent. Use the provided past solution to write a polite, short response to the customer."},
            {"role": "user", "content": f"Customer Issue: {new_issue}\n\nCompany Policy: {past_solution}"}
        ],
        model="openai/gpt-oss-120b",
    )
    
    return response.choices[0].message.content

# ==========================================
# RUN THE TEST
# ==========================================
if __name__ == "__main__":
    print("--- HARNESS ENGINEERING AGENT READY ---")
    
    user_issue = input("Type a customer issue (e.g., 'I want a refund'): ")
    
    if user_issue.strip() == "":
        user_issue = "My password isn't working and I can't access my account."
        print(f"No input given. Using default test: '{user_issue}'")
        
    final_answer = handle_customer_issue(user_issue)
    
    print("\n--- FINAL AUTOMATED RESPONSE ---")
    print(final_answer)