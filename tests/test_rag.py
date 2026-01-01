"""Basic tests for RAG components."""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.features.rag.chunker import Chunker
from src.features.persona.tone_manager import ToneManager
from src.common.constants import TONE_INTERN, TONE_STYLIST, TONE_EDITOR


def test_chunker():
    """Test semantic chunking."""
    chunker = Chunker(chunk_size=200)
    
    text = """
This is the first paragraph. It contains important information about fashion.

This is the second paragraph. It continues the discussion with more details.

This is the third paragraph. It concludes the topic with final thoughts.
    """
    
    chunks = chunker.chunk_document(
        text=text,
        source="Test Document",
        topic="test",
        tone="neutral"
    )
    
    assert len(chunks) > 0, "Chunker should create at least one chunk"
    assert 'text' in chunks[0], "Chunk should have text"
    assert 'metadata' in chunks[0], "Chunk should have metadata"
    assert chunks[0]['metadata']['source'] == "Test Document"
    
    print("✅ Chunker test passed")


def test_tone_manager():
    """Test tone validation."""
    # Valid tones
    for tone in [TONE_INTERN, TONE_STYLIST, TONE_EDITOR]:
        validated = ToneManager.validate_tone(tone)
        assert validated == tone, f"Tone {tone} should be valid"
    
    # Invalid tone
    try:
        ToneManager.validate_tone(99)
        assert False, "Should raise ValueError for invalid tone"
    except ValueError:
        pass
    
    # Tone names
    assert "Intern" in ToneManager.get_tone_name(TONE_INTERN)
    assert "Stylist" in ToneManager.get_tone_name(TONE_STYLIST)
    assert "Editor" in ToneManager.get_tone_name(TONE_EDITOR)
    
    print("✅ ToneManager test passed")


if __name__ == '__main__':
    test_chunker()
    test_tone_manager()
    print("\n✅ All tests passed!")
