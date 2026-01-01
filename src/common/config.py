"""Configuration loader for Project Velvet."""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class Config:
    """Application configuration."""
    
    # Gemini Settings
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "models/text-embedding-004")
    LLM_MODEL = os.getenv("LLM_MODEL", "gemini-2.0-flash-exp")
    
    # Vector Database
    VECTOR_DB_PATH = os.getenv("VECTOR_DB_PATH", "./data/vector_db")
    COLLECTION_NAME = "fashion_knowledge"
    
    # RAG Settings
    TOP_K_RESULTS = 5  # Number of chunks to retrieve
    
    # Project Paths
    PROJECT_ROOT = Path(__file__).parent.parent.parent
    DATA_DIR = PROJECT_ROOT / "data"
    KNOWLEDGE_BASE_DIR = DATA_DIR / "knowledge_base"
    
    @classmethod
    def validate(cls):
        """Validate required configuration."""
        if not cls.GEMINI_API_KEY:
            raise ValueError(
                "GEMINI_API_KEY not found. "
                "Please set it in .env file or environment variables."
            )
        return True


# Validate on import
Config.validate()
