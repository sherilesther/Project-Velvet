"""RAG retrieval operations."""

from typing import List, Dict, Any, Optional

from src.database.vector_store import VectorStore
from src.features.rag.embedder import Embedder
from src.common.config import Config
from src.common.logger import setup_logger

logger = setup_logger(__name__)


class Retriever:
    """Handles RAG retrieval from vector store."""
    
    def __init__(self):
        """Initialize retriever with vector store and embedder."""
        self.vector_store = VectorStore()
        self.embedder = Embedder()
        self.collection_name = Config.COLLECTION_NAME
    
    def retrieve(
        self,
        query: str,
        top_k: int = None,
        topic_filter: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """Retrieve relevant documents for a query.
        
        Args:
            query: Search query
            top_k: Number of results to return
            topic_filter: Optional topic to filter by
            
        Returns:
            List of retrieved documents with text and metadata
        """
        top_k = top_k or Config.TOP_K_RESULTS
        
        # Generate query embedding
        logger.info(f"Retrieving {top_k} results for query: {query[:50]}...")
        query_embedding = self.embedder.embed_text(query)
        
        # Build metadata filter if topic specified
        where = {"topic": topic_filter} if topic_filter else None
        
        # Query vector store
        results = self.vector_store.query(
            collection_name=self.collection_name,
            query_embedding=query_embedding,
            n_results=top_k,
            where=where
        )
        
        # Format results
        documents = []
        if results['documents'] and len(results['documents']) > 0:
            for i, doc_text in enumerate(results['documents'][0]):
                metadata = results['metadatas'][0][i] if results['metadatas'] else {}
                documents.append({
                    'text': doc_text,
                    'metadata': metadata,
                    'distance': results['distances'][0][i] if results.get('distances') else None
                })
        
        logger.info(f"Retrieved {len(documents)} relevant documents")
        return documents
    
    def format_context(self, documents: List[Dict[str, Any]]) -> str:
        """Format retrieved documents into context string.
        
        Args:
            documents: Retrieved documents
            
        Returns:
            Formatted context string
        """
        if not documents:
            return "No relevant fashion knowledge found."
        
        context_parts = []
        for i, doc in enumerate(documents, 1):
            source = doc['metadata'].get('source', 'Unknown')
            text = doc['text']
            context_parts.append(f"[Source {i}: {source}]\n{text}\n")
        
        return "\n---\n".join(context_parts)
