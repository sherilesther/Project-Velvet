"""Tone management and selection."""

from src.common.constants import TONE_INTERN, TONE_STYLIST, TONE_EDITOR, TONE_NAMES
from src.common.logger import setup_logger

logger = setup_logger(__name__)


class ToneManager:
    """Manages tone selection and validation."""
    
    VALID_TONES = [TONE_INTERN, TONE_STYLIST, TONE_EDITOR]
    
    @staticmethod
    def validate_tone(tone: int) -> int:
        """Validate and return tone level.
        
        Args:
            tone: Requested tone level
            
        Returns:
            Valid tone level
            
        Raises:
            ValueError: If tone is invalid
        """
        if tone not in ToneManager.VALID_TONES:
            raise ValueError(
                f"Invalid tone level: {tone}. "
                f"Valid options: {ToneManager.VALID_TONES}"
            )
        return tone
    
    @staticmethod
    def get_tone_name(tone: int) -> str:
        """Get the name of a tone level.
        
        Args:
            tone: Tone level
            
        Returns:
            Tone name
        """
        return TONE_NAMES.get(tone, "Unknown")
    
    @staticmethod
    def describe_tones() -> str:
        """Get description of all available tones.
        
        Returns:
            Formatted string describing all tones
        """
        descriptions = []
        descriptions.append("Available Tones:")
        descriptions.append(f"  {TONE_INTERN}: {TONE_NAMES[TONE_INTERN]} - Gentle and educational")
        descriptions.append(f"  {TONE_STYLIST}: {TONE_NAMES[TONE_STYLIST]} - Professional and direct")
        descriptions.append(f"  {TONE_EDITOR}: {TONE_NAMES[TONE_EDITOR]} - Ruthless and witty")
        return "\n".join(descriptions)
