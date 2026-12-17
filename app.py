import asyncio
import os
import sys
import streamlit as st
from dotenv import load_dotenv
from google import genai
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

st.set_page_config(page_title="AI Coding Agent (MCP + RAG)", page_icon="🤖", layout="wide")
st.title("🤖 Autonomous AI Software Engineer")
st.caption("Powered by Gemini LLM + ChromaDB Vector RAG + MCP Server + Self-Healing Loop")

# Sidebar: PDF Knowledge Base Uploader & File Settings
with st.sidebar:
    st.header("📚 Vector RAG Knowledge Base")
    uploaded_pdfs = st.file_uploader("Upload PDFs / Rules (.pdf, .txt)", type=["pdf", "txt"], accept_multiple_files=True)
    if uploaded_pdfs:
        os.makedirs("docs", exist_ok=True)
        for file in uploaded_pdfs:
            with open(os.path.join("docs", file.name), "wb") as f:
                f.write(file.getbuffer())
        st.success(f"Saved {len(uploaded_pdfs)} file(s) to docs/!")

    st.divider()
    target_filename = st.text_input("📄 Output File Name", value="generated_app.py")
    if not target_filename.endswith(".py"):
        target_filename += ".py"

    st.divider()
    st.subheader("📂 Active Docs in RAG")
    os.makedirs("docs", exist_ok=True)
    for doc in os.listdir("docs"):
        st.text(f"• {doc}")

# Short-Term Chat Memory
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if "code" in msg:
            st.code(msg["code"], language="python")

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

async def run_mcp_pipeline(user_task: str, filename: str, status_box):
    server_params = StdioServerParameters(command=sys.executable, args=["mcp_server.py"])

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            status_box.write("🔍 **Step 1:** Searching PDFs via ChromaDB Vector RAG (MCP)...")
            rules = extract_text(await session.call_tool("search_notes", {"topic": user_task}))

            # Include recent chat memory for context
            history_text = "\n".join(f"{m['role']}: {m['content']}" for m in st.session_state.messages[-4:])

            prompt = f"""
            You are an AI Coding Agent. Follow these strict rules from the user's documents:
            {rules}

            Recent Conversation Context:
            {history_text}

            Current User Task: {user_task}
            Use Python input() functions where interactive user input makes sense, and handle errors safely with try/except.
            Return ONLY raw Python code (no markdown backticks, no explanation).
            """

            for attempt in range(1, 4):
                status_box.write(f"🧠 **Step 2 (Attempt {attempt}/3):** Generating Python code...")
                code = call_llm(prompt)

                status_box.write(f"🛠️ **Step 3:** Saving `{filename}` via MCP Tool...")
                await session.call_tool("save_code_file", {"filename": filename, "code": code})

                status_box.write(f"🧪 **Step 4:** Running automated self-healing test on `{filename}`...")
                test_out = extract_text(await session.call_tool("test_python_file", {"filename": filename}))

                if test_out.startswith("SUCCESS:"):
                    status_box.update(label=f"✅ Completed & Verified on Attempt {attempt}!", state="complete")
                    return code, test_out.replace("SUCCESS:", "").strip()
                else:
                    status_box.write(f"⚠️ Error found on Attempt {attempt}, self-healing...")
                    prompt = f"Fix this error while keeping rules:\n{rules}\n\nCode:\n{code}\n\nError:\n{test_out}\nReturn ONLY raw Python code."

            status_box.update(label="⚠️ Generated code (check manual test)", state="error")
            return code, "Auto-test exceeded 3 attempts."

# Chat Input Box
if prompt_input := st.chat_input("Ask me to build any Python program (e.g., EMI Calculator)..."):
    st.session_state.messages.append({"role": "user", "content": prompt_input})
    with st.chat_message("user"):
        st.markdown(prompt_input)

    with st.chat_message("assistant"):
        with st.status("🤖 AI Agent working...", expanded=True) as status:
            generated_code, test_output = asyncio.run(run_mcp_pipeline(prompt_input, target_filename, status))

        st.markdown(f"Here is your verified **`{target_filename}`** (saved to your folder):")
        st.code(generated_code, language="python")
        with st.expander("📺 View Auto-Test Output"):
            st.text(test_output)

        st.download_button(
            label=f"⬇️ Download {target_filename}",
            data=generated_code,
            file_name=target_filename,
            mime="text/x-python"
        )

    st.session_state.messages.append({
        "role": "assistant",
        "content": f"Generated `{target_filename}`:",
        "code": generated_code
    })
