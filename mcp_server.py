import os
import subprocess
import sys
import chromadb
from pypdf import PdfReader
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("MyVectorRAGAssistant")

chroma_client = chromadb.PersistentClient(path="./vector_db")
collection = chroma_client.get_or_create_collection(name="my_knowledge_base")

def index_documents():
    """Indexes any new .txt and .pdf files inside ./docs into ChromaDB."""
    os.makedirs("docs", exist_ok=True)
    existing_ids = set(collection.get()["ids"])
    chunks, ids = [], []

    for filename in os.listdir("docs"):
        filepath = os.path.join("docs", filename)
        text = ""
        if filename.endswith(".txt"):
            with open(filepath, "r", encoding="utf-8") as f:
                text = f.read()
        elif filename.endswith(".pdf"):
            reader = PdfReader(filepath)
            text = "\n".join(page.extract_text() or "" for page in reader.pages)

        for i in range(0, len(text), 500):
            chunk_id = f"{filename}_{i}"
            if chunk_id not in existing_ids:
                chunk = text[i:i+500].strip()
                if chunk:
                    chunks.append(chunk)
                    ids.append(chunk_id)

    if chunks:
        collection.add(documents=chunks, ids=ids)

@mcp.tool()
def search_notes(topic: str) -> str:
    """True Vector RAG Tool: Searches PDFs & notes using ChromaDB semantic embeddings."""
    index_documents()
    if collection.count() == 0:
        return "No documents found in docs/ folder. Follow clean Python coding standards."

    results = collection.query(query_texts=[topic], n_results=3)
    matched_chunks = "\n---\n".join(results["documents"][0])
    return f"Relevant Knowledge from Vector DB:\n{matched_chunks}"

@mcp.tool()
def save_code_file(filename: str, code: str) -> str:
    """Action Tool: Creates and saves a code file in the local folder."""
    with open(filename, "w", encoding="utf-8") as f:
        f.write(code)
    return f"Successfully created {filename}!"

@mcp.tool()
def test_python_file(filename: str) -> str:
    """Testing Tool: Auto-tests scripts using simulated inputs."""
    dummy_inputs = "10\n5\nhello\n1\n2\n3\n"
    result = subprocess.run(
        [sys.executable, filename],
        input=dummy_inputs,
        capture_output=True,
        text=True,
        timeout=10
    )
    if result.returncode == 0:
        return f"SUCCESS:\n{result.stdout}"
    return f"ERROR:\n{result.stderr}"

if __name__ == "__main__":
    mcp.run()
