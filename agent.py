import asyncio
import os
import subprocess
import sys
from dotenv import load_dotenv
from google import genai
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def extract_text(result):
    items = result.content
    return items[0].text if isinstance(items, list) and items else str(items)

def call_llm(prompt: str) -> str:
    available_models = [
        m.name for m in client.models.list()
        if "flash" in m.name.lower() and "generateContent" in (m.supported_actions or [])
    ]
    for model_name in available_models:
        try:
            response = client.models.generate_content(model=model_name, contents=prompt)
            return response.text.strip().removeprefix("```python").removesuffix("```").strip()
        except Exception:
            continue
    raise RuntimeError("All models busy. Try again in 10 seconds!")

async def run_agent():
    server_params = StdioServerParameters(command=sys.executable, args=["mcp_server.py"])

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            print("🤖 Self-Healing Interactive AI Agent Ready!")

            filename = input("\n📄 Enter new file name (e.g., calc.py): ").strip()
            if not filename.endswith(".py"):
                filename += ".py"

            user_task = input("👉 Enter your task: ")

            print("\n🔍 Step 1: Reading rules from RAG (notes.txt)...")
            rules = extract_text(await session.call_tool("search_notes", {"topic": user_task}))

            prompt = f"""
            You are an AI Coding Agent. Follow these strict rules:
            {rules}

            User Task: {user_task}
            IMPORTANT: Use Python input() functions so the user can enter values interactively.
            Also handle invalid inputs or division by zero safely with try/except.
            Return ONLY raw Python code (no markdown backticks, no explanation).
            """

            max_attempts = 3
            passed = False
            for attempt in range(1, max_attempts + 1):
                print(f"\n🧠 Attempt {attempt}/{max_attempts}: Generating interactive code...")
                code = call_llm(prompt)

                print(f"🛠️ Saving code to {filename} via MCP...")
                await session.call_tool("save_code_file", {"filename": filename, "code": code})

                print(f"🧪 Auto-testing {filename} via MCP...")
                test_output = extract_text(await session.call_tool("test_python_file", {"filename": filename}))

                if test_output.startswith("SUCCESS:"):
                    print(f"✅ Auto-Test Passed on Attempt {attempt}!")
                    passed = True
                    break
                else:
                    print(f"⚠️ Bug detected on Attempt {attempt}:\n{test_output}")
                    if attempt < max_attempts:
                        print("🔄 Feeding error back to LLM to self-heal...")
                        prompt = f"""
                        Fix the error in this interactive Python code while keeping these rules:
                        {rules}

                        Broken Code:
                        {code}

                        Error Message:
                        {test_output}

                        Return ONLY the fixed raw Python code.
                        """

            if not passed:
                print("❌ Could not auto-fix after 3 attempts.")
                return

    print(f"\n🚀 Now running {filename} for YOUR live input!\n" + "-"*45)
    subprocess.run([sys.executable, filename])

if __name__ == "__main__":
    asyncio.run(run_agent())
