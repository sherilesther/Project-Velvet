"""Data ingestion script to populate the vector database."""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.database.vector_store import VectorStore
from src.features.rag.embedder import Embedder
from src.features.rag.chunker import Chunker
from src.common.config import Config
from src.common.logger import setup_logger

logger = setup_logger(__name__)


def ingest_knowledge_base():
    """Ingest all knowledge base documents into the vector store."""
    
    logger.info("Starting knowledge base ingestion...")
    
    # Initialize components
    vector_store = VectorStore()
    embedder = Embedder()
    chunker = Chunker(chunk_size=600, overlap=100)
    
    # Knowledge base directory
    kb_dir = Config.KNOWLEDGE_BASE_DIR
    
    if not kb_dir.exists():
        logger.error(f"Knowledge base directory not found: {kb_dir}")
        return
    
    # Process each file
    all_chunks = []
    all_texts = []
    all_metadatas = []
    
    file_mappings = {
        'color_theory.txt': {'topic': 'color', 'tone': 'authoritative', 'era': 'timeless'},
        'silhouette_rules.txt': {'topic': 'silhouette', 'tone': 'intellectual', 'era': 'modern'},
        'menswear_etiquette.txt': {'topic': 'etiquette', 'tone': 'traditional', 'era': '2020s'},
        'fashion_history.txt': {'topic': 'history', 'tone': 'scholarly', 'era': '1947-2020'}
    }
    
    for txt_file in kb_dir.glob('*.txt'):
        logger.info(f"Processing {txt_file.name}...")
        
        # Read file
        with open(txt_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Get metadata for this file
        file_metadata = file_mappings.get(txt_file.name, {
            'topic': 'general',
            'tone': 'neutral',
            'era': 'modern'
        })
        
        # Chunk the document
        chunks = chunker.chunk_document(
            text=content,
            source=txt_file.stem.replace('_', ' ').title(),
            topic=file_metadata['topic'],
            tone=file_metadata['tone'],
            era=file_metadata['era']
        )
        
        # Collect chunks
        for chunk in chunks:
            all_chunks.append(chunk)
            all_texts.append(chunk['text'])
            all_metadatas.append(chunk['metadata'])
        
        logger.info(f"  → Created {len(chunks)} chunks")
    
    if not all_texts:
        logger.error("No documents found to ingest!")
        return
    
    # Generate embeddings
    logger.info(f"\nGenerating embeddings for {len(all_texts)} chunks...")
    embeddings = embedder.embed_batch(all_texts)
    
    # Create unique IDs
    ids = [f"chunk_{i}" for i in range(len(all_texts))]
    
    # Add to vector store
    logger.info(f"Adding {len(all_texts)} chunks to vector store...")
    vector_store.add_documents(
        collection_name=Config.COLLECTION_NAME,
        documents=all_texts,
        embeddings=embeddings,
        metadatas=all_metadatas,
        ids=ids
    )
    
    # Verify
    count = vector_store.count(Config.COLLECTION_NAME)
    logger.info(f"\n✅ Ingestion complete! Vector store contains {count} documents.")
    
    # Show sample
    logger.info("\nSample metadata tags:")
    for metadata in all_metadatas[:3]:
        logger.info(f"  - {metadata}")


if __name__ == '__main__':
    try:
        ingest_knowledge_base()
    except Exception as e:
        logger.error(f"Ingestion failed: {str(e)}")
        raise
