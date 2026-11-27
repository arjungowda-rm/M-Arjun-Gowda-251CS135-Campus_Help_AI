
#stage 3
#backend building using fastapi creating the prompt and making a request to the ollama api

import requests
from typing import Literal
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
#impoting the search functions from retriever.py
from retriever import(
    keyword_search,
    semantic_search,
    hybrid_search
)
app = FastAPI(title="CampusHandbook AI")
#creating a pydantic model for the request body
class AskRequest(BaseModel):
    query:str=Field(min_length=1)
    search_model:Literal[
        "keyword",
        "semantic",
        "hybrid",
        "none"
    ] = "hybrid"
#creating the /ask endpoint
@app.post("/ask")
def ask(request:AskRequest):
    query=request.query
    search_mode=request.search_model
    if search_mode=="keyword":
        retrieved_chunks=keyword_search(query,k=3)
    elif search_mode=="semantic":
        retrieved_chunks=semantic_search(query,k=3)
    elif search_mode=="hybrid":
        retrieved_chunks=hybrid_search(query,k=3)
    else:
        retrieved_chunks=[]
    sources=[
        {
            "id":chunk.metadata.get("chunk_id","unknown"),
            "text":chunk.page_content
        }
        for chunk in retrieved_chunks
    ]
    #the none prompt
    if search_mode=="none":
        prompt = f"""Answer the student's question directly.
                     Question:
                     {query}
                """
    else:
        #prompt generation using the retrieved chunks
        context="\n\n".join(
            f"[{source['id']}]\n{source['text']}"
            for source in sources
        )
        prompt = f"""You are CampusHelp AI.
                     Rules:
                        1. Use ONLY the provided context.
                        2. Do NOT use outside knowledge.
                        3. Every answer MUST end with the Chunk ID(s) used.
                        4. If information is missing, answer exactly:
                        'I could not find this information in the campus handbook.'
                     Context:
                     {context}
                     Question:
                     {query}
                """
    try:
        #making a request to the Ollama API
        response=requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3.2",
                "prompt": prompt,
                "stream": False
            }
        )
        response.raise_for_status()
        answer=response.json()["response"]
    except Exception as error:
        raise HTTPException(
            status_code=502,
            detail=f"Ollama request failed: {error}"
        )
    return {
        "answer":answer,
        "sources":sources
    }