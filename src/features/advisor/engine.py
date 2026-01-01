"""Main RAG engine orchestrating retrieval and LLM synthesis."""

import google.generativeai as genai
from typing import Optional

from src.features.rag.retriever import Retriever
from src.features.persona.prompts import get_prompt
from src.features.persona.tone_manager import ToneManager
from src.features.advisor.formatter import ResponseFormatter
from src.common.config import Config
from src.common.logger import setup_logger

logger = setup_logger(__name__)

# Configure Gemini
genai.configure(api_key=Config.GEMINI_API_KEY)


class AdvisorEngine:
    """Main RAG-powered fashion advisor engine."""
    
    def __init__(self):
        """Initialize the advisor engine."""
        self.retriever = Retriever()
        self.formatter = ResponseFormatter()
        self.model = Config.LLM_MODEL
        logger.info("Advisor engine initialized")
    
    def get_advice(
        self,
        query: str,
        tone_level: int = 2,
        topic_filter: Optional[str] = None
    ) -> str:
        """Get fashion advice for a query.
        
        Args:
            query: User's fashion question
            tone_level: Personality tone (1-3)
            topic_filter: Optional topic to focus retrieval
            
        Returns:
            Formatted advice with citations
        """
        try:
            # Validate tone
            tone_level = ToneManager.validate_tone(tone_level)
            tone_name = ToneManager.get_tone_name(tone_level)
            logger.info(f"Processing query with tone: {tone_name}")
            
            # Step 1: Retrieve relevant knowledge
            documents = self.retriever.retrieve(
                query=query,
                topic_filter=topic_filter
            )
            
            if not documents:
                return self.formatter.format_error(
                    "No relevant fashion knowledge found. "
                    "Please ensure the knowledge base is populated."
                )
            
            # Step 2: Build context
            context = self.retriever.format_context(documents)
            
            # Step 3: Get persona prompt
            prompt = get_prompt(tone_level, context, query)
            
            # Step 4: Call LLM
            logger.info(f"Calling LLM ({self.model})...")
            model = genai.GenerativeModel(self.model)
            response = model.generate_content(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=0.7,
                    max_output_tokens=500
                )
            )
            
            llm_response = response.text
            
            # Step 5: Extract sources and format
            sources = self.formatter.extract_sources(documents)
            final_response = self.formatter.format_response(llm_response, sources)
            
            logger.info("Advice generated successfully")
            return final_response
            
        except Exception as e:
            logger.error(f"Error generating advice: {str(e)}")
            return self.formatter.format_error(str(e))
