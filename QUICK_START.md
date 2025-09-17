# Quick Start Guide

Get the RAG Documentation Q&A System running in under 5 minutes!

## Prerequisites

- Python 3.8 or higher
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))

## 1-Minute Setup

### Option A: Automated Setup (Recommended)
```bash
# Run the setup script
python setup.py

# Edit .env file and add your API key
# OPENAI_API_KEY=your_api_key_here

# Test the system
python main.py status
```

### Option B: Manual Setup
```bash
# Install dependencies
pip install -r requirements.txt

# Copy configuration template
copy .env.example .env

# Edit .env and add your OpenAI API key
# OPENAI_API_KEY=your_api_key_here
```

## First Run

```bash
# Check system status
python main.py status

# Start interactive Q&A
python main.py query

# Or ask a single question
python main.py query -q "What is the default rate limit?"
```

## Windows Users

Double-click one of these files for easy access:
- `run_system.bat` - Batch file with menu
- `run_system.ps1` - PowerShell script with menu

## Sample Questions to Try

- "What is the default rate limit?"
- "How do I authenticate API requests?"
- "What endpoints are available for user data?"
- "What happens when I exceed rate limits?"
- "How do I generate an API key?"

## Expected Output

```
Ask a question: What is the default rate limit?

[INFO] Processing your question...

Answer:
The default rate limit is 100 requests per minute and 1,000 requests per hour. 
Exceeding these limits will result in a 429 Too Many Requests error response. [rate_limits.md]

Sources:
  • rate_limits.md

Relevance Scores:
  • rate_limits.md: 0.847

Usage: 156 tokens
```

## Troubleshooting

### "OpenAI API key not configured"
1. Get an API key from [OpenAI](https://platform.openai.com/api-keys)
2. Edit `.env` file: `OPENAI_API_KEY=your_key_here`
3. Run `python main.py status` to verify

### "Python not found"
1. Install Python from [python.org](https://python.org)
2. Make sure to check "Add Python to PATH" during installation
3. Restart your terminal/command prompt

### "No documents loaded"
- The `documents/` folder should contain 3 `.md` files
- Check that the files exist and are readable

### Import errors
```bash
pip install -r requirements.txt
```

## Need Help?

- Check `USAGE.md` for detailed instructions
- Run `python main.py -v query` for debug information
- Review `design_choices.md` for technical details

## What's Next?

- Explore the interactive mode: `python main.py query`
- Check system validation: `python validate_system.py`
- Read the full documentation in `USAGE.md`

---

**You're ready to ask your docs!**