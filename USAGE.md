# Usage Guide - Ask Our Docs RAG System

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Set Up OpenAI API Key
Create a `.env` file in the project root:
```bash
OPENAI_API_KEY=your_openai_api_key_here
```

Or set as environment variable:
```bash
export OPENAI_API_KEY=your_openai_api_key_here
```

### 3. Run the System
```bash
# Interactive mode
python main.py query

# Single question mode
python main.py query -q "What is the default rate limit?"

# Check system status
python main.py status
```

## Commands

### Initialize System
```bash
python main.py initialize
```
- Loads and processes all documents
- Creates vector embeddings
- Caches embeddings for faster subsequent runs

### Query System
```bash
# Interactive mode
python main.py query

# Single question
python main.py query -q "How do I authenticate API requests?"

# Custom documents path
python main.py query -d /path/to/documents
```

### Check Status
```bash
python main.py status
```
Shows:
- Configuration settings
- Available documents
- API key status

## Configuration Options

### Environment Variables
Create a `.env` file or set environment variables:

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
DOCUMENTS_PATH=documents
CACHE_EMBEDDINGS=true
```

## Example Usage

### Sample Questions
Try asking questions like:
- "What is the default rate limit?"
- "How do I authenticate API requests?"
- "What endpoints are available for user data?"
- "What happens when I exceed the rate limit?"
- "How do I generate an API key?"

### Expected Output
```
Ask a question: What is the default rate limit?

[INFO] Processing your question...

Answer:
The default rate limit is 100 requests per minute and 1,000 requests per hour. Exceeding these limits will result in a 429 Too Many Requests error response. [rate_limits.md]

Sources:
  • rate_limits.md

Relevance Scores:
  • rate_limits.md: 0.847

Usage: 156 tokens
```

## Troubleshooting

### Common Issues

#### 1. "OpenAI API key not configured"
- Set your API key in `.env` file or environment variable
- Ensure the key is valid and has sufficient credits

#### 2. "No documents loaded"
- Check that the `documents` folder exists
- Ensure it contains `.md` files
- Verify file permissions

#### 3. "No relevant information found"
- Try rephrasing your question
- Check if the topic is covered in the available documents
- Lower the similarity threshold in configuration

#### 4. Import errors
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Check Python version (3.8+ recommended)

### Verbose Mode
For debugging, use verbose mode:
```bash
python main.py -v query
```

## Performance Tips

### First Run
- First run will be slower as it generates embeddings
- Subsequent runs use cached embeddings for faster startup

### Memory Usage
- System uses ~50-100MB for the provided documents
- Memory usage scales with document size and embedding dimensions

### API Costs
- Typical query costs 100-500 tokens (~$0.0002-0.001)
- Costs depend on context size and response length

## Customization

### Adding New Documents
1. Add `.md` files to the `documents` folder
2. Run `python main.py initialize` to reprocess
3. System will automatically include new documents

### Changing Models
Set environment variables:
```bash
# Use GPT-4 (more expensive but higher quality)
OPENAI_MODEL=gpt-4

# Use different embedding model
EMBEDDING_MODEL=all-mpnet-base-v2
```

### Tuning Parameters
Adjust in `.env` file:
```bash
# Larger chunks for more context
CHUNK_SIZE=800
CHUNK_OVERLAP=100

# More chunks for comprehensive answers
TOP_K_CHUNKS=5

# Lower threshold for more results
SIMILARITY_THRESHOLD=0.2
```

## Integration

### Using as a Library
```python
from src.rag_system import RAGSystem

# Initialize system
rag = RAGSystem()
rag.initialize()
rag.load_and_process_documents()

# Query
response = rag.query("What is the rate limit?")
print(response['answer'])
```

### API Integration
The system can be easily wrapped in a web API using Flask or FastAPI for integration with other applications.

## Support

For issues or questions:
1. Check this usage guide
2. Review the `design_choices.md` for technical details
3. Enable verbose mode for debugging information
4. Check the logs for specific error messages