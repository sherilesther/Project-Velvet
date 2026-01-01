# Contributing to Project Velvet

Thank you for your interest in contributing! This project is designed as an interview/educational demonstration of RAG (Retrieval-Augmented Generation) systems.

## How to Contribute

### Reporting Issues

- Check if the issue already exists
- Provide clear reproduction steps
- Include your Python version and OS

### Pull Requests

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Make your changes
4. Run tests: `python tests/test_rag.py`
5. Commit with clear messages
6. Push and create a PR

## Development Setup

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/project-velvet.git
cd project-velvet

# Set up environment
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Configure
cp .env.example .env
# Add your GEMINI_API_KEY

# Test
python tests/test_rag.py
```

## Code Style

- Follow PEP 8
- Use type hints where appropriate
- Add docstrings to functions
- Keep functions focused (single responsibility)

## Project Structure

This project follows a **feature-based architecture**:
- Each feature is self-contained in `src/features/`
- Shared utilities go in `src/common/`
- Keep separation of concerns

## Areas for Contribution

### Knowledge Base
Add more fashion knowledge documents to `data/knowledge_base/`:
- Color theory expansions
- Designer biographies
- Fashion era guides
- Cultural context

### Features
- Web UI (Streamlit/Flask)
- Image upload and analysis
- Multi-language support
- Voice interface

### Improvements
- Better chunking strategies
- Enhanced citation formatting
- Performance optimizations
- Additional tests

## Testing

Before submitting:
```bash
python tests/test_rag.py
```

Add tests for new features in `tests/`.

## Questions?

Open an issue for discussion!
