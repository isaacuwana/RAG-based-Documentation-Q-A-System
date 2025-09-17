"""
Setup script for the RAG Documentation Q&A System.
"""
import os
import sys
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible."""
    if sys.version_info < (3, 8):
        print(" Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    print(f" Python version: {sys.version.split()[0]}")
    return True

def install_dependencies():
    """Install required dependencies."""
    print("\n Installing dependencies...")
    try:
        import subprocess
        result = subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print(" Dependencies installed successfully")
            return True
        else:
            print(f" Failed to install dependencies: {result.stderr}")
            return False
    except Exception as e:
        print(f" Error installing dependencies: {e}")
        return False

def setup_environment():
    """Set up environment configuration."""
    print("\n Setting up environment...")
    
    env_file = Path(".env")
    env_example = Path(".env.example")
    
    if env_file.exists():
        print(" .env file already exists")
        return True
    
    if env_example.exists():
        # Copy example to .env
        with open(env_example, 'r') as f:
            content = f.read()
        
        with open(env_file, 'w') as f:
            f.write(content)
        
        print(" Created .env file from template")
        print("  Please edit .env file and add your OpenAI API key")
        return True
    else:
        # Create basic .env file
        basic_env = """# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-3.5-turbo

# Embedding Configuration  
EMBEDDING_MODEL=all-MiniLM-L6-v2

# Document Processing
CHUNK_SIZE=500
CHUNK_OVERLAP=50

# Retrieval Configuration
TOP_K_CHUNKS=3
SIMILARITY_THRESHOLD=0.3

# System Configuration
DOCUMENTS_PATH=documents
CACHE_EMBEDDINGS=true
"""
        with open(env_file, 'w') as f:
            f.write(basic_env)
        
        print(" Created basic .env file")
        print("  Please edit .env file and add your OpenAI API key")
        return True

def check_documents():
    """Check if documents directory exists."""
    print("\n Checking documents...")
    
    docs_path = Path("documents")
    if not docs_path.exists():
        print(" Documents directory not found")
        return False
    
    md_files = list(docs_path.glob("*.md"))
    if not md_files:
        print(" No markdown files found in documents directory")
        return False
    
    print(f" Found {len(md_files)} document(s):")
    for file in md_files:
        print(f"   • {file.name}")
    
    return True

def main():
    """Main setup function."""
    print(" RAG Documentation Q&A System Setup")
    print("=" * 50)
    
    success = True
    
    # Check Python version
    if not check_python_version():
        success = False
    
    # Install dependencies
    if success and not install_dependencies():
        success = False
    
    # Setup environment
    if success and not setup_environment():
        success = False
    
    # Check documents
    if success and not check_documents():
        success = False
    
    print("\n" + "=" * 50)
    
    if success:
        print(" Setup completed successfully!")
        print("\nNext steps:")
        print("1. Edit .env file and add your OpenAI API key")
        print("2. Run: python main.py status")
        print("3. Run: python main.py query")
        print("\nFor testing: python test_system.py")
    else:
        print(" Setup failed. Please check the errors above.")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())