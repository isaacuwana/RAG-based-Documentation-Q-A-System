"""
Main CLI interface for the RAG-based documentation Q&A system.
"""
import os
import sys
import logging
from pathlib import Path
import click
from colorama import init, Fore, Style

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from src.rag_system import RAGSystem
from src.config import Config

# Initialize colorama for cross-platform colored output
init()

def setup_logging(verbose: bool = False):
    """Setup logging configuration."""
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler(sys.stdout)
        ]
    )

def print_banner():
    """Print application banner."""
    banner = f"""
{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗
║                    Ask Our Docs - RAG Q&A Bot                           ║
║              Technical Documentation Assistant                          ║
╚═════════════════════════════════════════════════════════════════════════╝{Style.RESET_ALL}
"""
    print(banner)

def print_status(message: str, status: str = "INFO"):
    """Print colored status message."""
    colors = {
        "INFO": Fore.BLUE,
        "SUCCESS": Fore.GREEN,
        "WARNING": Fore.YELLOW,
        "ERROR": Fore.RED
    }
    color = colors.get(status, Fore.WHITE)
    print(f"{color}[{status}]{Style.RESET_ALL} {message}")

def print_response(response: dict):
    """Print formatted response."""
    print(f"\n{Fore.GREEN}Answer:{Style.RESET_ALL}")
    print(f"{response['answer']}")
    
    if response.get('sources'):
        print(f"\n{Fore.BLUE}Sources:{Style.RESET_ALL}")
        for source in response['sources']:
            print(f"  • {source}")
    
    if response.get('similarity_scores'):
        print(f"\n{Fore.YELLOW}Relevance Scores:{Style.RESET_ALL}")
        for score_info in response['similarity_scores']:
            print(f"  • {score_info['source']}: {score_info['similarity']:.3f}")
    
    if response.get('tokens_used'):
        tokens = response['tokens_used']
        print(f"\n{Fore.MAGENTA}Usage:{Style.RESET_ALL} {tokens['total_tokens']} tokens")

@click.group()
@click.option('--verbose', '-v', is_flag=True, help='Enable verbose logging')
@click.pass_context
def cli(ctx, verbose):
    """RAG-based Q&A system for technical documentation."""
    ctx.ensure_object(dict)
    ctx.obj['verbose'] = verbose
    setup_logging(verbose)

@cli.command()
@click.option('--documents-path', '-d', default='documents', 
              help='Path to documents directory')
@click.pass_context
def initialize(ctx, documents_path):
    """Initialize the RAG system and process documents."""
    print_banner()
    print_status("Initializing RAG system...")
    
    try:
        # Create RAG system
        rag_system = RAGSystem()
        
        # Initialize components
        if not rag_system.initialize(documents_path):
            print_status("Failed to initialize RAG system", "ERROR")
            sys.exit(1)
        
        print_status("RAG system initialized successfully", "SUCCESS")
        
        # Load and process documents
        print_status("Loading and processing documents...")
        if not rag_system.load_and_process_documents():
            print_status("Failed to load and process documents", "ERROR")
            sys.exit(1)
        
        print_status("Documents processed successfully", "SUCCESS")
        
        # Show system status
        status = rag_system.get_system_status()
        print(f"\n{Fore.CYAN}System Status:{Style.RESET_ALL}")
        print(f"  Documents loaded: {status['data']['documents_loaded']}")
        print(f"  Chunks created: {status['data']['chunks_created']}")
        print(f"  Embedding dimension: {status['embeddings']['embedding_dimension']}")
        print(f"  Memory usage: {status['embeddings']['memory_usage_mb']:.1f} MB")
        
        print(f"\n{Fore.GREEN}✓ System ready for queries!{Style.RESET_ALL}")
        print(f"Use '{Fore.YELLOW}python main.py query{Style.RESET_ALL}' to start asking questions.")
        
    except Exception as e:
        print_status(f"Error during initialization: {e}", "ERROR")
        if ctx.obj['verbose']:
            import traceback
            traceback.print_exc()
        sys.exit(1)

@cli.command()
@click.option('--documents-path', '-d', default='documents',
              help='Path to documents directory')
@click.option('--question', '-q', help='Question to ask (optional, will prompt if not provided)')
@click.pass_context
def query(ctx, documents_path, question):
    """Query the RAG system with questions."""
    try:
        # Initialize RAG system
        print_status("Initializing RAG system...")
        rag_system = RAGSystem()
        
        if not rag_system.initialize(documents_path):
            print_status("Failed to initialize RAG system", "ERROR")
            sys.exit(1)
        
        if not rag_system.load_and_process_documents():
            print_status("Failed to load and process documents", "ERROR")
            sys.exit(1)
        
        print_status("System ready!", "SUCCESS")
        
        # Interactive query loop
        if question:
            # Single question mode
            print(f"\n{Fore.CYAN}Question:{Style.RESET_ALL} {question}")
            response = rag_system.query(question)
            print_response(response)
        else:
            # Interactive mode
            print_banner()
            print(f"{Fore.GREEN}Interactive Q&A Mode{Style.RESET_ALL}")
            print(f"Available documents: {', '.join(rag_system.list_available_documents())}")
            print(f"Type '{Fore.YELLOW}exit{Style.RESET_ALL}' or '{Fore.YELLOW}quit{Style.RESET_ALL}' to end the session.\n")
            
            while True:
                try:
                    user_question = input(f"{Fore.CYAN}Ask a question:{Style.RESET_ALL} ").strip()
                    
                    if user_question.lower() in ['exit', 'quit', 'q']:
                        print(f"\n{Fore.GREEN}Thank you for using Ask Our Docs!{Style.RESET_ALL}")
                        break
                    
                    if not user_question:
                        continue
                    
                    print_status("Processing your question...")
                    response = rag_system.query(user_question)
                    print_response(response)
                    print("-" * 80)
                    
                except KeyboardInterrupt:
                    print(f"\n\n{Fore.GREEN}Thank you for using Ask Our Docs!{Style.RESET_ALL}")
                    break
                except Exception as e:
                    print_status(f"Error processing question: {e}", "ERROR")
                    if ctx.obj['verbose']:
                        import traceback
                        traceback.print_exc()
        
    except Exception as e:
        print_status(f"Error: {e}", "ERROR")
        if ctx.obj['verbose']:
            import traceback
            traceback.print_exc()
        sys.exit(1)

@cli.command()
@click.option('--documents-path', '-d', default='documents',
              help='Path to documents directory')
def status(documents_path):
    """Show system status and configuration."""
    print_banner()
    
    try:
        # Show configuration
        config = Config()
        print(f"{Fore.CYAN}Configuration:{Style.RESET_ALL}")
        print(f"  OpenAI Model: {config.OPENAI_MODEL}")
        print(f"  Embedding Model: {config.EMBEDDING_MODEL}")
        print(f"  Chunk Size: {config.CHUNK_SIZE}")
        print(f"  Chunk Overlap: {config.CHUNK_OVERLAP}")
        print(f"  Top-K Chunks: {config.TOP_K_CHUNKS}")
        print(f"  Similarity Threshold: {config.SIMILARITY_THRESHOLD}")
        print(f"  Documents Path: {documents_path}")
        
        # Check if documents exist
        docs_path = Path(documents_path)
        if docs_path.exists():
            md_files = list(docs_path.glob("*.md"))
            print(f"\n{Fore.CYAN}Available Documents:{Style.RESET_ALL}")
            for file in md_files:
                size = file.stat().st_size
                print(f"  • {file.name} ({size:,} bytes)")
        else:
            print_status(f"Documents directory not found: {documents_path}", "WARNING")
        
        # Check API key
        if config.OPENAI_API_KEY:
            print_status("OpenAI API key configured", "SUCCESS")
        else:
            print_status("OpenAI API key not configured", "WARNING")
            print("  Set OPENAI_API_KEY environment variable or create a .env file")
        
    except Exception as e:
        print_status(f"Error checking status: {e}", "ERROR")

if __name__ == '__main__':
    cli()