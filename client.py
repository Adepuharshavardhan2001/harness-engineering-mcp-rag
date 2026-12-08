import asyncio
import os
import sys  # <--- Added to fix the Windows MCP bug
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))

async def main():
    print("--- HARNESS ENGINEERING: MCP CLIENT STARTING ---")
    
    # Use sys.executable to ensure Windows uses the correct Python path
    server_params = StdioServerParameters(command=sys.executable, args=["server.py"])
    
    try:
        async with stdio_client(server_params) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                
                print("Connected to MCP Server successfully!")
                
                # Get user input
                user_issue = input("Type a customer issue (e.g., 'I want a refund'): ")
                print(f"\nNew Customer Issue: '{user_issue}'\n")
                
                # 1. Agent uses the MCP tool to search the Knowledge Base
                print("Agent is calling the MCP Knowledge Base tool...")
                result = await session.call_tool("search_knowledge_base", arguments={"query": user_issue})
                past_solution = result.content[0].text
                print(f"Found Past Solution: {past_solution}\n")
                
                # 2. Agent generates the final response
                print("Agent is generating the final response...")
                response = groq_client.chat.completions.create(
                    messages=[
                        {"role": "system", "content": "You are a helpful customer support agent. Use the provided past solution to write a polite, short response."},
                        {"role": "user", "content": f"Issue: {user_issue}\nPolicy: {past_solution}"}
                    ],
                    model="openai/gpt-oss-120b",
                )
                
                print("\n--- FINAL AUTOMATED RESPONSE ---")
                print(response.choices[0].message.content)
                
    except Exception as e:
        print(f"\nConnection Error: {e}")
        print("Make sure your server.py is in the same folder and has no syntax errors.")

if __name__ == "__main__":
    asyncio.run(main())