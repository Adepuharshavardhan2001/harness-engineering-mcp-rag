# Harness Engineering: Agentic Customer Support RAG (MCP)

## Overview
This project demonstrates **Harness Engineering** for AI Agents using the **Model Context Protocol (MCP)**. It builds a reliable, grounded AI workflow that uses a local Vector Database (ChromaDB) to prevent hallucinations and provide accurate customer support.

## Architecture
1. **MCP Server (`server.py`)**: Initializes a ChromaDB Knowledge Base and exposes a `search_knowledge_base` tool to the AI.
2. **The Harness / Client (`client.py`)**: Connects to the MCP server, calls the knowledge base tool, and uses Groq (Llama 3) to generate a context-aware response based on the retrieved policy.

## How to Run
1. Clone the repo and create a virtual environment.
2. Install dependencies: `pip install "mcp<2.0" groq chromadb python-dotenv`
3. Create a `.env` file with `GROQ_API_KEY=your_key_here`
4. Run the client: `python client.py`
