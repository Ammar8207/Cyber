"""
FastAPI backend for RAG search over Docusaurus documentation
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import os
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
import asyncio

# Load environment variables
load_dotenv()

app = FastAPI(title="Docusaurus RAG API")

_model = None


def get_embedding_model():
    global _model
    if _model is None:
        model_name = os.getenv("EMBEDDING_MODEL_NAME", "sentence-transformers/all-MiniLM-L6-v2")
        _model = SentenceTransformer(model_name)
    return _model

# Enable CORS for Docusaurus frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, restrict to your Docusaurus domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class SearchRequest(BaseModel):
    query: str
    top_k: Optional[int] = 5

class SearchResult(BaseModel):
    content: str
    source_url: str
    score: float
    section: Optional[str] = ""

class SearchResponse(BaseModel):
    answer: str
    results: List[SearchResult]


async def embed_query(query: str) -> List[float]:
    """Generate embedding for search query using local sentence-transformers model"""
    try:
        model = get_embedding_model()
        embedding = model.encode([query], normalize_embeddings=True)[0].tolist()
        return embedding
    except Exception as e:
        print(f"Error embedding query: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to embed query: {str(e)}")

async def search_qdrant(query_embedding: List[float], qdrant_url: str, qdrant_api_key: str, collection_name: str, top_k: int = 5):
    """Search Qdrant for similar vectors"""
    try:
        import httpx

        endpoint = qdrant_url.rstrip('/') + f"/collections/{collection_name}/points/search"
        headers = {"api-key": qdrant_api_key, "Content-Type": "application/json"}
        payload = {
            "vector": query_embedding,
            "limit": top_k,
            "with_payload": True
        }

        async with httpx.AsyncClient(timeout=30) as client:
            resp = await client.post(endpoint, headers=headers, json=payload)
            resp.raise_for_status()
            data = resp.json()
            search_results = data.get("result", [])
        
        results = []
        for result in search_results:
            payload = result.get("payload", {})
            results.append(SearchResult(
                content=payload.get("content", ""),
                source_url=payload.get("source_url", ""),
                section=payload.get("section", ""),
                score=result.get("score", 0.0)
            ))

        return results
        
    except Exception as e:
        print(f"Error searching Qdrant: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to search: {str(e)}")

def generate_answer(query: str, results: List[SearchResult]) -> str:
    """Generate an answer from search results by combining relevant chunks"""
    if not results:
        return "I couldn't find any relevant information in the documentation."
    
    # Combine information from top results to create a more complete answer
    # Use the best matching result as primary source
    top_result = results[0]
    
    # Get the full content or a substantial portion
    answer_text = top_result.content.strip()
    
    # If content is very short, try to add context from second result
    if len(answer_text) < 200 and len(results) > 1:
        second_result = results[1]
        answer_text += " " + second_result.content.strip()
    
    # Limit to reasonable length but more than before
    if len(answer_text) > 800:
        # Try to cut at sentence boundary
        truncated = answer_text[:800]
        last_period = truncated.rfind('.')
        if last_period > 500:  # Make sure we're not cutting too short
            answer_text = truncated[:last_period+1]
        else:
            answer_text = truncated + "..."
    
    return f"Based on the documentation: {answer_text}"

@app.get("/")
async def root():
    return {"message": "Docusaurus RAG API is running", "status": "ok"}

@app.post("/search", response_model=SearchResponse)
async def search(request: SearchRequest):
    """
    Search the documentation and return relevant results with an answer
    """
    try:
        # Get configuration from environment
        qdrant_url = os.getenv("QDRANT_URL")
        qdrant_api_key = os.getenv("QDRANT_API_KEY")
        collection_name = os.getenv("QDRANT_COLLECTION_NAME", "docusaurus_docs")

        if not all([qdrant_url, qdrant_api_key]):
            raise HTTPException(status_code=500, detail="Missing required environment variables")

        # Embed the query
        query_embedding = await embed_query(request.query)
        
        # Search Qdrant
        results = await search_qdrant(
            query_embedding,
            qdrant_url,
            qdrant_api_key,
            collection_name,
            request.top_k
        )
        
        # Generate answer
        answer = generate_answer(request.query, results)
        
        return SearchResponse(
            answer=answer,
            results=results
        )
    except Exception as e:
        print(f"Search error: {e}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Search failed: {str(e)}")

@app.get("/health")
async def health():
    """Health check endpoint"""
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
