# RAG-based Documentation Q&A System

A Retrieval-Augmented Generation (RAG) system for answering questions based on technical documentation. Built with a modular architecture for maintainability and scalability.

## Quick Start

### 1. Setup
```bash
# Run the setup script
python setup.py

# Or manually:
pip install -r requirements.txt
cp .env.example .env
# Edit .env and add your OpenAI API key
```

### 2. Run
```bash
# Interactive Q&A
python main.py query

# Single question
python main.py query -q "What is the default rate limit?"

# Check system status
python main.py status
```

## Requirements Fulfilled

**Load & Process Documents**: Automatically ingests markdown files from `/documents` folder  
**Chunking & Embedding**: Semantic-aware chunking with sentence transformer embeddings  
**Question Answering**: CLI interface with vector similarity search and LLM integration  
**Cite Sources**: Mandatory source citations in format `[filename.md]`  

## Architecture

### Modular Design
```
src/
├── config.py           # Configuration management
├── document_loader.py  # Document loading and parsing
├── text_processor.py   # Semantic chunking
├── embeddings.py       # Vector embeddings with caching
├── llm_client.py       # OpenAI API integration
└── rag_system.py       # Main orchestration
```

### Key Features
- **Professional CLI** with colored output and progress bars
- **Embedding Caching** for fast subsequent runs
- **Configurable Parameters** via environment variables
- **Error Handling** with graceful degradation
- **Comprehensive Logging** with debug mode
- **Source Attribution** with similarity scores

## Technical Choices

### Libraries Selected
- **Sentence Transformers**: `all-MiniLM-L6-v2` for efficient semantic embeddings
- **OpenAI API**: `gpt-3.5-turbo` for high-quality response generation
- **Scikit-learn**: Cosine similarity for vector search
- **Click**: Professional CLI framework

### Chunking Strategy
- **Semantic-first**: Preserves markdown structure (headers, paragraphs)
- **Size-aware**: 500 characters with 50-character overlap
- **Smart boundaries**: Prefers sentence endings over hard cuts

### Prompt Engineering
- **Strict context adherence**: Prevents hallucination
- **Mandatory citations**: Ensures traceability
- **Structured context**: Clear source attribution with relevance scores

See [`design_choices.md`](design_choices.md) for detailed technical decisions.

## Usage Examples

### Sample Questions
```bash
python main.py query -q "What is the default rate limit?"
python main.py query -q "How do I authenticate API requests?"
python main.py query -q "What endpoints are available for user data?"
```

### Expected Output
```
Answer:
The default rate limit is 100 requests per minute and 1,000 requests per hour. 
Exceeding these limits will result in a 429 Too Many Requests error response. [rate_limits.md]

Sources:
  • rate_limits.md

Relevance Scores:
  • rate_limits.md: 0.847
```

## Configuration

### Environment Variables
```bash
# Required
OPENAI_API_KEY=your_api_key_here

# Optional (with defaults)
OPENAI_MODEL=gpt-3.5-turbo
EMBEDDING_MODEL=all-MiniLM-L6-v2
CHUNK_SIZE=500
CHUNK_OVERLAP=50
TOP_K_CHUNKS=3
SIMILARITY_THRESHOLD=0.3
```

## Testing

```bash
# Run system tests
python test_system.py

# Check system status
python main.py status

# Verbose mode for debugging
python main.py -v query
```

## Project Structure

```
├── documents/              # Source documentation
│   ├── api_authentication.md
│   ├── data_endpoints.md
│   └── rate_limits.md
├── src/                   # Source code modules
├── main.py               # CLI interface
├── requirements.txt      # Dependencies
├── design_choices.md     # Technical decisions
├── USAGE.md             # Detailed usage guide
├── setup.py             # Setup automation
└── test_system.py       # System tests
```

## Development

### Adding New Documents
1. Add `.md` files to `documents/` folder
2. Run `python main.py initialize` to reprocess
3. System automatically includes new content

### Integration as Library
```python
from src.rag_system import RAGSystem

rag = RAGSystem()
rag.initialize()
rag.load_and_process_documents()

response = rag.query("Your question here")
print(response['answer'])
```

## Documentation

- [`USAGE.md`](USAGE.md) - Comprehensive usage guide
- [`design_choices.md`](design_choices.md) - Technical architecture decisions
- [`.env.example`](.env.example) - Configuration template

## Performance

- **First run**: ~10-30 seconds (embedding generation)
- **Subsequent runs**: ~2-5 seconds (cached embeddings)
- **Memory usage**: ~50-100MB for provided documents
- **API cost**: ~$0.0002-0.001 per query

## Troubleshooting

### Common Issues
1. **"OpenAI API key not configured"** → Set `OPENAI_API_KEY` in `.env`
2. **"No documents loaded"** → Check `documents/` folder exists with `.md` files
3. **"No relevant information found"** → Try rephrasing or lower similarity threshold

Use `python main.py -v query` for detailed debugging information.

## Future Enhancements

- Vector database integration for larger collections
- Multi-modal support (images, tables)
- Local LLM support for privacy
- Web API interface
- Query analytics and feedback loops

---

**Built with by Isaac Adeyeye for Seismic Consulting Group**

