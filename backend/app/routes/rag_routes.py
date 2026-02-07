"""RAG and LLM integration routes."""

from fastapi import APIRouter, HTTPException, UploadFile, File
from pydantic import BaseModel
from typing import List
from app.rag import query_rag, add_document_to_rag, init_rag
from app.llm import generate_analysis_with_llm, answer_rag_query

router = APIRouter()


class RAGQueryRequest(BaseModel):
    """RAG query request."""
    query: str
    n_results: int = 3


class RAGQueryResponse(BaseModel):
    """RAG query response."""
    query: str
    answer: str
    sources: list


class DocumentUploadRequest(BaseModel):
    """Document upload request."""
    title: str
    content: str


@router.post("/rag-query", response_model=RAGQueryResponse)
async def rag_query(request: RAGQueryRequest):
    """Query the RAG system."""
    try:
        # Retrieve documents from ChromaDB
        documents = query_rag(request.query, request.n_results)
        
        # Use LLM to answer based on documents
        answer = answer_rag_query(request.query, documents)
        
        # Extract sources
        sources = [doc.get('source', 'unknown') for doc in documents]
        
        return RAGQueryResponse(
            query=request.query,
            answer=answer,
            sources=sources
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/upload-docs")
async def upload_documents(request: DocumentUploadRequest):
    """Upload a document to the RAG system."""
    try:
        success = add_document_to_rag(
            doc_id=request.title.lower().replace(" ", "_"),
            content=request.content,
            source=request.title
        )
        
        if success:
            return {"message": f"Document '{request.title}' uploaded successfully"}
        else:
            raise HTTPException(status_code=400, detail="Failed to upload document")
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/rag-status")
async def rag_status():
    """Get RAG system status."""
    try:
        # Initialize/load documents
        doc_count = init_rag()
        
        return {
            "status": "ready",
            "documents_loaded": doc_count,
            "message": f"RAG system initialized with {doc_count} documents"
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
