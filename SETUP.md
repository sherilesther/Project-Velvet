# Project Velvet: Quick Setup Guide

## Prerequisites

- Python 3.8 or higher
- Google Gemini API key ([Get one here](https://makersuite.google.com/app/apikey))
- Basic command-line knowledge

## Setup Steps (5 minutes)

### 1. Clone/Navigate to Project
```bash
cd "/home/sandy/Projects/Project Velvet"
```

### 2. Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure API Key
```bash
# Copy the example env file
cp .env.example .env

# Edit .env and add your Gemini API key
# GEMINI_API_KEY=your-actual-key-here
```

### 5. Populate Knowledge Base (One-time)
```bash
python scripts/ingest_knowledge.py
```

This will:
- Read all fashion knowledge documents from `data/knowledge_base/`
- Chunk them semantically with metadata
- Generate embeddings using Gemini
- Store everything in ChromaDB vector database

**Expected output**: "✅ Ingestion complete! Vector store contains X documents."

### 6. Run Tests (Optional)
```bash
python tests/test_rag.py
```

Should show: "✅ All tests passed!"

## Usage

### Single Query Mode
```bash
python src/cli.py --tone 3 --query "Can I wear red sneakers with a navy suit?"
```

**Tone levels:**
- `--tone 1` = The Intern (gentle, educational)
- `--tone 2` = The Stylist (professional, direct) [default]
- `--tone 3` = The Editor-in-Chief (ruthless, witty)

### Interactive Mode
```bash
python src/cli.py --interactive --tone 2
```

**Interactive commands:**
- Type any fashion question
- `tone <1-3>` - Change personality
- `help` - Show available commands
- `quit` - Exit

## Demo Queries

Try these to see the system in action:

1. **Color theory**: "Is it okay to wear blue and green together?"
2. **Silhouette**: "Why are low-rise jeans unflattering?"
3. **Dress codes**: "What does 'Black Tie Creative' mean?"
4. **History**: "Why did Dior's New Look matter?"

## Troubleshooting

### "GEMINI_API_KEY not found"
→ Make sure you created `.env` file and added your API key

### "No relevant fashion knowledge found"
→ Run the ingestion script: `python scripts/ingest_knowledge.py`

### Import errors
→ Make sure virtual environment is activated: `source venv/bin/activate`

## Project Structure

```
project-velvet/
├── src/
│   ├── features/         # Core features
│   │   ├── rag/          # Retrieval & embeddings
│   │   ├── persona/      # Tone prompts
│   │   └── advisor/      # Main engine
│   ├── common/           # Config & utilities
│   ├── database/         # Vector store
│   └── cli.py            # Entry point
├── data/
│   ├── knowledge_base/   # Fashion texts
│   └── vector_db/        # ChromaDB (auto-created)
└── scripts/
    └── ingest_knowledge.py
```

## Interview Demo Flow

1. **Show the knowledge base** (`data/knowledge_base/`) - curated fashion expertise
2. **Run ingestion** to demonstrate RAG pipeline
3. **Ask same question at all 3 tones** to show persona system
4. **Show citations** to prove RAG is working
5. **Interactive mode** for live Q&A

## Next Steps

- Add more fashion knowledge documents to `data/knowledge_base/`
- Re-run ingestion to expand the knowledge
- Build a web UI (Streamlit/Flask)
- Add image analysis capabilities
- Fine-tune for even more personality

---

**Questions?** Check `README.md` or review the code in `src/`
