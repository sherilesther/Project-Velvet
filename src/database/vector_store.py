"""ChromaDB vector store connection and operations."""

import chromadb
from chromadb.config import Settings
from typing import List, Dict, Any, Optional
from pathlib import Path

from src.common.config import Config
from src.common.logger import setup_logger

logger = setup_logger(__name__)


class VectorStore:
    """Manages ChromaDB vector store operations."""
    
    def __init__(self, persist_directory: Optional[str] = None):
        """Initialize ChromaDB client.
        
        Args:
            persist_directory: Path to persist the database
        """
        self.persist_directory = persist_directory or Config.VECTOR_DB_PATH
        Path(self.persist_directory).mkdir(parents=True, exist_ok=True)
        
        self.client = chromadb.PersistentClient(
            path=self.persist_directory,
            settings=Settings(anonymized_telemetry=False)
        )
        logger.info(f"ChromaDB initialized at {self.persist_directory}")
    
    def get_or_create_collection(self, name: str):
        """Get or create a collection.
        
        Args:
            name: Collection name
            
        Returns:
            ChromaDB collection
        """
        collection = self.client.get_or_create_collection(
            name=name,
            metadata={"hnsw:space": "cosine"}
        )
        logger.info(f"Collection '{name}' ready")
        return collection
    
    def add_documents(
        self,
        collection_name: str,
        documents: List[str],
        embeddings: List[List[float]],
        metadatas: Optional[List[Dict[str, Any]]] = None,
        ids: Optional[List[str]] = None
    ):
        """Add documents to a collection.
        
        Args:
            collection_name: Name of the collection
            documents: List of text documents
            embeddings: List of embedding vectors
            metadatas: Optional metadata for each document
            ids: Optional IDs for each document
        """
        collection = self.get_or_create_collection(collection_name)
        
        if ids is None:
            ids = [f"doc_{i}" for i in range(len(documents))]
        
        collection.add(
            documents=documents,
            embeddings=embeddings,
            metadatas=metadatas,
            ids=ids
        )
        logger.info(f"Added {len(documents)} documents to '{collection_name}'")
    
    def query(
        self,
        collection_name: str,
        query_embedding: List[float],
        n_results: int = 5,
        where: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """Query the collection.
        
        Args:
            collection_name: Name of the collection
            query_embedding: Query embedding vector
            n_results: Number of results to return
            where: Optional metadata filter
            
        Returns:
            Query results with documents and metadata
        """
        collection = self.get_or_create_collection(collection_name)
        
        results = collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results,
            where=where
        )
        return results
    
    def count(self, collection_name: str) -> int:
        """Count documents in collection.
        
        Args:
            collection_name: Name of the collection
            
        Returns:
            Number of documents
        """
        collection = self.get_or_create_collection(collection_name)
        return collection.count()
