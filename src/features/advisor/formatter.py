"""Response formatting and citation extraction."""

from typing import List, Dict, Any
from src.common.logger import setup_logger

logger = setup_logger(__name__)


class ResponseFormatter:
    """Formats advisor responses with citations."""
    
    @staticmethod
    def extract_sources(documents: List[Dict[str, Any]]) -> List[str]:
        """Extract unique sources from retrieved documents.
        
        Args:
            documents: Retrieved documents with metadata
            
        Returns:
            List of unique source names
        """
        sources = []
        seen = set()
        
        for doc in documents:
            source = doc.get('metadata', {}).get('source', 'Unknown Source')
            if source not in seen:
                sources.append(source)
                seen.add(source)
        
        return sources
    
    @staticmethod
    def format_response(
        llm_response: str,
        sources: List[str]
    ) -> str:
        """Format the final response with citations.
        
        Args:
            llm_response: Raw LLM response
            sources: List of source citations
            
        Returns:
            Formatted response string
        """
        output_parts = [llm_response]
        
        # Add citations section if sources available
        if sources:
            output_parts.append("\n\n" + "="*60)
            output_parts.append("📚 **Sources Referenced:**")
            for i, source in enumerate(sources, 1):
                output_parts.append(f"  {i}. {source}")
        
        return "\n".join(output_parts)
    
    @staticmethod
    def format_error(error_message: str) -> str:
        """Format error messages for user display.
        
        Args:
            error_message: Error description
            
        Returns:
            Formatted error string
        """
        return f"❌ **Error:** {error_message}"
