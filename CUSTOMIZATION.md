# Customization Guide

This guide shows you how to customize Project Velvet for your needs.

## 🔑 Configuration Options

All configuration is done through the `.env` file.

### 1. Copy the Template

```bash
cp .env.example .env
```

### 2. Required Settings

**GEMINI_API_KEY** (Required)
```bash
GEMINI_API_KEY=your_actual_api_key_here
```
Get yours at: https://makersuite.google.com/app/apikey

### 3. Optional Model Settings

**Change the LLM model**:
```bash
# Faster, less expensive (default)
LLM_MODEL=gemini-2.0-flash-exp

# More capable, slower
LLM_MODEL=gemini-pro

# Alternative flash model
LLM_MODEL=gemini-1.5-flash
```

**Change embedding model**:
```bash
# Latest, most accurate (default)
EMBEDDING_MODEL=models/text-embedding-004

# Older version
EMBEDDING_MODEL=models/embedding-001
```

### 4. Storage Location

**Vector database path**:
```bash
# Default (relative to project root)
VECTOR_DB_PATH=./data/vector_db

# Custom location
VECTOR_DB_PATH=/path/to/your/vector/storage
```

## 🎨 Customizing Personalities

Edit `src/features/persona/prompts.py` to modify the three tone levels.

### Example: Make Tone 3 Even More Savage

```python
PROMPT_EDITOR = BASE_INSTRUCTIONS + """
You are "The Devil Wears Prada Editor" - ruthlessly brilliant and terrifyingly witty.

Your voice:
- Devastatingly cutting
- References obscure fashion history
- Questions life choices, not just fashion choices
- Use phrases like "Absolutely not.", "This is tragic.", "Did you even try?"

Example tone:
"This is a crime against silhouette. The only thing this outfit is suitable for 
is a retrospective on 'Fashion Mistakes of the 2000s.' Please reconsider every 
choice that led you here. Dior would weep."

Now provide your advice:
"""
```

### Adding a Fourth Tone Level

1. Add constant in `src/common/constants.py`:
```python
TONE_EDITOR = 3
TONE_AVANT_GARDE = 4  # New!

TONE_NAMES = {
    TONE_INTERN: "The Intern",
    TONE_STYLIST: "The Stylist",
    TONE_EDITOR: "The Editor-in-Chief",
    TONE_AVANT_GARDE: "The Avant-Garde Artist"  # New!
}
```

2. Add prompt in `src/features/persona/prompts.py`:
```python
PROMPT_AVANT_GARDE = BASE_INSTRUCTIONS + """
You are an experimental fashion theorist who sees clothing as conceptual art...
"""

PERSONA_PROMPTS = {
    TONE_INTERN: PROMPT_INTERN,
    TONE_STYLIST: PROMPT_STYLIST,
    TONE_EDITOR: PROMPT_EDITOR,
    TONE_AVANT_GARDE: PROMPT_AVANT_GARDE  # New!
}
```

3. Update `src/features/persona/tone_manager.py`:
```python
VALID_TONES = [TONE_INTERN, TONE_STYLIST, TONE_EDITOR, TONE_AVANT_GARDE]
```

## 📚 Customizing Knowledge Base

### Adding New Documents

1. Create a `.txt` file in `data/knowledge_base/`:
```bash
touch data/knowledge_base/streetwear_culture.txt
```

2. Add content with clear structure:
```
STREETWEAR CULTURE AND HISTORY

Origins of Streetwear
[Your content here...]

Key Brands and Designers
[Your content here...]
```

3. Re-run ingestion:
```bash
python scripts/ingest_knowledge.py
```

### Customizing Chunking

Edit `scripts/ingest_knowledge.py` to change metadata:

```python
file_mappings = {
    'color_theory.txt': {'topic': 'color', 'tone': 'authoritative', 'era': 'timeless'},
    'streetwear_culture.txt': {'topic': 'streetwear', 'tone': 'contemporary', 'era': '2020s'},
    # Add your files here
}
```

### Adjusting Chunk Size

In `scripts/ingest_knowledge.py`:
```python
chunker = Chunker(
    chunk_size=600,  # Increase for longer contexts
    overlap=100      # Overlap between chunks
)
```

## 🎯 RAG Retrieval Settings

### Number of Retrieved Documents

Edit `src/common/config.py`:
```python
class Config:
    # More chunks = more context, slower response
    TOP_K_RESULTS = 5  # Default
    
    # Try:
    # TOP_K_RESULTS = 3   # Faster, less context
    # TOP_K_RESULTS = 10  # Slower, more context
```

### Topic-Specific Retrieval

Modify `src/features/advisor/engine.py` to filter by topic:
```python
def get_advice(self, query: str, tone_level: int = 2, topic_filter: str = None):
    # Example: only retrieve from "color" topic
    documents = self.retriever.retrieve(
        query=query,
        topic_filter="color"  # or "silhouette", "etiquette", etc.
    )
```

## 🖥️ CLI Customization

### Default Tone

Edit `src/cli.py`:
```python
@click.option(
    '--tone', '-t',
    type=int,
    default=3,  # Changed from 2 to 3 (Editor as default)
    help='Tone level: 1=Intern, 2=Stylist, 3=Editor (default: 3)'
)
```

### CLI Colors and Styling

Using the Rich library, customize `src/cli.py`:
```python
# Change welcome panel color
console.print(Panel.fit(
    "[bold red]Project Velvet[/bold red]\n"  # Changed from magenta to red
    "[dim]The Anna Wintour Simulator[/dim]",
    border_style="red"  # Changed border
))
```

## 🔧 Advanced Customizations

### Temperature and Response Length

Edit `src/features/advisor/engine.py`:
```python
response = model.generate_content(
    prompt,
    generation_config=genai.types.GenerationConfig(
        temperature=0.9,      # Higher = more creative (default: 0.7)
        max_output_tokens=800 # Longer responses (default: 500)
    )
)
```

### Custom Safety Settings

```python
import google.generativeai as genai

response = model.generate_content(
    prompt,
    safety_settings={
        'HARM_CATEGORY_HARASSMENT': 'BLOCK_NONE',
        'HARM_CATEGORY_HATE_SPEECH': 'BLOCK_ONLY_HIGH',
    }
)
```

### Adding Logging

Edit `src/common/logger.py`:
```python
# Change default log level
def setup_logger(name: str, level: int = logging.DEBUG):  # Changed from INFO
```

## 📊 Usage Tracking

Add simple usage tracking in `src/features/advisor/engine.py`:

```python
import json
from datetime import datetime

def get_advice(self, query: str, tone_level: int = 2):
    # Track usage
    log_entry = {
        'timestamp': datetime.now().isoformat(),
        'query': query[:50],  # First 50 chars
        'tone': tone_level
    }
    
    with open('usage_log.json', 'a') as f:
        f.write(json.dumps(log_entry) + '\n')
    
    # Continue with normal processing...
```

## 🌐 Multi-Language Support

Add translations for prompts:

1. Create `src/features/persona/prompts_es.py` (Spanish):
```python
PROMPT_EDITOR_ES = """
Eres "La Editora en Jefe" - despiadada, ingeniosa, intelectualmente superior...
"""
```

2. Detect language and select prompt accordingly

## 🔌 API Integration (Instead of CLI)

Create `src/api.py` for web integration:
```python
from flask import Flask, request, jsonify
from src.features.advisor.engine import AdvisorEngine

app = Flask(__name__)
engine = AdvisorEngine()

@app.route('/advice', methods=['POST'])
def get_advice():
    data = request.json
    query = data.get('query')
    tone = data.get('tone', 2)
    
    response = engine.get_advice(query, tone_level=tone)
    return jsonify({'response': response})

if __name__ == '__main__':
    app.run(port=5000)
```

---

## Quick Customization Checklist

- [ ] Copy `.env.example` to `.env`
- [ ] Add your `GEMINI_API_KEY`
- [ ] Choose your preferred models
- [ ] Add custom knowledge documents
- [ ] Adjust tone personalities if desired
- [ ] Customize CLI colors/text
- [ ] Set default tone level
- [ ] Re-run ingestion after knowledge changes

**Remember**: After any changes to knowledge base or chunking, re-run:
```bash
python scripts/ingest_knowledge.py
```
