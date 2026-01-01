"""Semantic text chunking with metadata."""

from typing import List, Dict, Any
import re

from src.common.logger import setup_logger

logger = setup_logger(__name__)


class Chunker:
    """Handles semantic text chunking."""
    
    def __init__(self, chunk_size: int = 500, overlap: int = 50):
        """Initialize chunker.
        
        Args:
            chunk_size: Target chunk size in characters
            overlap: Overlap between chunks in characters
        """
        self.chunk_size = chunk_size
        self.overlap = overlap
    
    def chunk_by_paragraphs(self, text: str, metadata: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        """Chunk text by paragraphs with semantic preservation.
        
        Args:
            text: Input text
            metadata: Metadata to attach to each chunk
            
        Returns:
            List of chunk dictionaries with text and metadata
        """
        # Split by double newlines (paragraphs)
        paragraphs = [p.strip() for p in re.split(r'\n\n+', text) if p.strip()]
        
        chunks = []
        current_chunk = ""
        
        for para in paragraphs:
            # If adding this paragraph exceeds chunk size, save current chunk
            if len(current_chunk) + len(para) > self.chunk_size and current_chunk:
                chunks.append({
                    'text': current_chunk.strip(),
                    'metadata': metadata or {}
                })
                # Start new chunk with overlap (last sentence of previous chunk)
                sentences = current_chunk.split('. ')
                current_chunk = sentences[-1] + ' ' if len(sentences) > 1 else ''
            
            current_chunk += para + '\n\n'
        
        # Add final chunk
        if current_chunk.strip():
            chunks.append({
                'text': current_chunk.strip(),
                'metadata': metadata or {}
            })
        
        logger.info(f"Created {len(chunks)} chunks from text")
        return chunks
    
    def chunk_document(
        self,
        text: str,
        source: str,
        topic: str = "general",
        tone: str = "neutral",
        era: str = "modern"
    ) -> List[Dict[str, Any]]:
        """Chunk a document with rich metadata.
        
        Args:
            text: Document text
            source: Source identifier (filename, book title, etc.)
            topic: Fashion topic (color, silhouette, etiquette, etc.)
            tone: Source tone (conservative, modern, provocative, etc.)
            era: Time period (1950s, 1990s, modern, etc.)
            
        Returns:
            List of chunks with metadata
        """
        metadata = {
            'source': source,
            'topic': topic,
            'tone': tone,
            'era': era
        }
        
        return self.chunk_by_paragraphs(text, metadata)
