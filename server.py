import logging
import chromadb
from chromadb.config import Settings
from mcp.server.fastmcp import FastMCP

# --- THE FIX: Disable noisy ChromaDB telemetry logs ---
logging.getLogger("chromadb").setLevel(logging.ERROR)

# 1. Initialize the MCP Server
mcp = FastMCP("HarnessedSupportAgent")

# 2. Setup the Knowledge Base (ChromaDB)
chroma_client = chromadb.Client(Settings(anonymized_telemetry=False))
collection = chroma_client.create_collection(name="support_kb")
collection.add(
    documents=[
        "If a customer is angry about a late delivery, offer them a 20% discount on their next order.",
        "If a customer cannot log in, ask them to reset their password via the 'Forgot Password' link.",
        "If a customer wants a refund, check if it is within 30 days. If yes, approve it immediately."
    ],
    ids=["rule1", "rule2", "rule3"]
)

# 3. Expose the Knowledge Base as an MCP Tool
@mcp.tool()
def search_knowledge_base(query: str) -> str:
    """Searches the Knowledge Base for past solutions to customer issues."""
    results = collection.query(query_texts=[query], n_results=1)
    return results['documents'][0][0]

if __name__ == "__main__":
    mcp.run()