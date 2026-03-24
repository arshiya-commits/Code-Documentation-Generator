from fastapi import FastAPI
from pydantic import BaseModel
from github_loader import fetch_github_files
from chunker import chunk_files
from embedder import embed_and_store
from retriever import retrieve
from llm import generate_docs
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

app = FastAPI()
stored_collection = {}  # simple in-memory store

class RepoRequest(BaseModel):
    repo_url: str

class QueryRequest(BaseModel):
    query: str

@app.post("/load-repo")
def load_repo(req: RepoRequest):
    files = fetch_github_files(req.repo_url)
    chunks = chunk_files(files)
    collection = embed_and_store(chunks)
    stored_collection["col"] = collection
    return {"message": f"Loaded {len(files)} files, {len(chunks)} chunks"}

@app.post("/generate-docs")
def generate(req: QueryRequest):
    if "col" not in stored_collection:
        return {"error": "Please load a repo first"}
    chunks = retrieve(req.query, stored_collection["col"])
    docs = generate_docs(chunks, req.query)
    return {"documentation": docs}