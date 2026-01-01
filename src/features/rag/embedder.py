"""Text embedding functionality using Gemini."""

from typing import List
import google.generativeai as genai

from src.common.config import Config
from src.common.logger import setup_logger

logger = setup_logger(__name__)

# Configure Gemini
genai.configure(api_key=Config.GEMINI_API_KEY)


class Embedder:
    """Handles text embedding generation."""
    
    def __init__(self, model: str = None):
        """Initialize embedder.
        
        Args:
            model: Embedding model name (default from config)
        """
        self.model = model or Config.EMBEDDING_MODEL
        logger.info(f"Embedder initialized with model: {self.model}")
    
    def embed_text(self, text: str) -> List[float]:
        """Generate embedding for a single text.
        
        Args:
            text: Input text
            
        Returns:
            Embedding vector
        """
        result = genai.embed_content(
            model=self.model,
            content=text,
            task_type="retrieval_document"
        )
        return result['embedding']
    
    def embed_batch(self, texts: List[str], batch_size: int = 100) -> List[List[float]]:
        """Generate embeddings for multiple texts.
        
        Args:
            texts: List of input texts
            batch_size: Number of texts per API call
            
        Returns:
            List of embedding vectors
        """
        all_embeddings = []
        
        for i in range(0, len(texts), batch_size):
            batch = texts[i:i + batch_size]
            logger.info(f"Embedding batch {i//batch_size + 1} ({len(batch)} texts)")
            
            # Gemini can handle batches natively
            for text in batch:
                result = genai.embed_content(
                    model=self.model,
                    content=text,
                    task_type="retrieval_document"
                )
                all_embeddings.append(result['embedding'])
        
        logger.info(f"Generated {len(all_embeddings)} embeddings")
        return all_embeddings
