# Project Velvet

A **RAG-powered fashion advisor** with personality. This AI doesn't just suggest outfits—it *critiques* them with the intellectual rigor and savage wit of a fashion editor.

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 🎯 What It Does

- **The Roast**: Analyzes fashion choices and delivers verdicts backed by fashion theory
- **The Archive**: Retrieves citations from curated fashion knowledge (RAG)
- **Tone Slider**: Three personality levels from gentle to ruthless
  - **The Intern** (Tone 1): Encouraging and educational
  - **The Stylist** (Tone 2): Professional and direct
  - **The Editor-in-Chief** (Tone 3): Intellectually savage

## 🏗️ Architecture

```
User Query → RAG Retrieval → LLM (with Persona) → Verdict + Citations
```

**Tech Stack**:
- **LLM**: Google Gemini 2.0 Flash
- **Vector Store**: ChromaDB (local)
- **Embeddings**: Google text-embedding-004
- **Interface**: CLI

## 🚀 Quick Start

### 1. Clone & Setup

```bash
git clone <repository-url>
cd "Project Velvet"

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure API Key

```bash
# Copy the example config
cp .env.example .env

# Edit .env and add your Gemini API key
# Get one here: https://makersuite.google.com/app/apikey
```

### 3. Populate Knowledge Base

```bash
# One-time setup: ingest fashion knowledge
python scripts/ingest_knowledge.py
```

### 4. Run the Advisor

```bash
# Single query mode
python src/cli.py --tone 3 --query "Can I wear brown shoes with a navy suit?"

# Interactive mode
python src/cli.py --interactive --tone 2
```

## 📂 Project Structure

```
project-velvet/
├── src/
│   ├── features/
│   │   ├── rag/              # Retrieval & embeddings
│   │   ├── persona/          # System prompts & tone management
│   │   └── advisor/          # Main RAG engine
│   ├── common/               # Config, logging, constants
│   ├── database/             # ChromaDB connection
│   └── cli.py                # CLI entry point
├── data/
│   ├── knowledge_base/       # Fashion texts
│   └── vector_db/            # ChromaDB storage (auto-created)
├── scripts/
│   └── ingest_knowledge.py   # Data ingestion script
├── tests/
│   └── test_rag.py          # Unit tests
├── .env.example              # Configuration template
└── requirements.txt          # Python dependencies
```

## 🎨 Usage Examples

### Demo Queries

1. **Color theory**: *"Is it okay to wear blue and green together?"*
2. **Silhouette**: *"Why are low-rise jeans unflattering?"*
3. **Dress codes**: *"What does 'Black Tie Creative' mean?"*
4. **History**: *"Why did Dior's New Look matter?"*

### Tone Comparison

Try the same query at different tones to see personality shifts:

```bash
# Gentle guidance
python src/cli.py --tone 1 --query "Can I wear red sneakers with a suit?"

# Professional advice
python src/cli.py --tone 2 --query "Can I wear red sneakers with a suit?"

# Savage critique
python src/cli.py --tone 3 --query "Can I wear red sneakers with a suit?"
```

### Interactive Mode

```bash
python src/cli.py --interactive --tone 2
```

**Commands**:
- Type any fashion question
- `tone <1-3>` - Change personality mid-conversation
- `help` - Show available commands
- `quit` - Exit

## 🧪 Testing

```bash
# Run unit tests
python tests/test_rag.py

# Should output: ✅ All tests passed!
```

## ⚙️ Configuration

See [`.env.example`](.env.example) for all configuration options:

- `GEMINI_API_KEY` - **Required**: Your Google Gemini API key
- `EMBEDDING_MODEL` - Embedding model (default: text-embedding-004)
- `LLM_MODEL` - Text generation model (default: gemini-2.0-flash-exp)
- `VECTOR_DB_PATH` - ChromaDB storage location

## 📚 Documentation

- [**SETUP.md**](SETUP.md) - Detailed setup instructions
- [**GEMINI_MIGRATION.md**](GEMINI_MIGRATION.md) - Migration from OpenAI to Gemini
- [**demo_queries.txt**](demo_queries.txt) - Sample questions for testing

## 🔧 Development

### Adding Knowledge

1. Add `.txt` files to `data/knowledge_base/`
2. Re-run ingestion: `python scripts/ingest_knowledge.py`
3. The system will automatically chunk, embed, and index new content

### Customizing Personas

Edit `src/features/persona/prompts.py` to modify tone personalities.

### Changing Models

Update `.env` file:
```bash
LLM_MODEL=gemini-pro  # Or gemini-1.5-flash, etc.
EMBEDDING_MODEL=models/embedding-001
```

## 🚧 Troubleshooting

| Issue | Solution |
|-------|----------|
| `GEMINI_API_KEY not found` | Create `.env` file from `.env.example` |
| `No relevant fashion knowledge found` | Run `python scripts/ingest_knowledge.py` |
| Import errors | Activate virtual environment: `source venv/bin/activate` |

## 🔮 Future Enhancements

- [ ] Web UI (Streamlit/Flask)
- [ ] Image analysis (outfit photo critique)
- [ ] Fine-tuning for enhanced personality
- [ ] Expanded knowledge base (books, articles)
- [ ] Multi-modal RAG (text + images)

## 📄 License

MIT License - See [LICENSE](LICENSE) file

## 🙏 Acknowledgments

Built with:
- Google Gemini API for LLM and embeddings
- ChromaDB for vector storage
- Click and Rich for CLI

---

**Built with conviction. Critiques with citations.** 🖤

*For interview/educational purposes. Not affiliated with Vogue or Anna Wintour.*
