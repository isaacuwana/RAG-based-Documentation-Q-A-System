#!/usr/bin/env python3
"""
Complete system validation script for the RAG Q&A system.
"""
import sys
import os
from pathlib import Path
import time

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

def test_imports():
    """Test all required imports."""
    print(" Testing Imports...")
    try:
        from src.config import Config
        from src.document_loader import DocumentLoader
        from src.text_processor import TextProcessor
        from src.embeddings import EmbeddingManager
        from src.llm_client import LLMClient
        from src.rag_system import RAGSystem
        print(" All imports successful")
        return True
    except Exception as e:
        print(f" Import failed: {e}")
        return False

def test_dependencies():
    """Test external dependencies."""
    print("\n Testing Dependencies...")
    try:
        import sentence_transformers
        import openai
        import numpy
        import sklearn
        import click
        import colorama
        import tqdm
        print(" All dependencies available")
        return True
    except Exception as e:
        print(f" Dependency missing: {e}")
        return False

def test_configuration():
    """Test configuration loading."""
    print("\n  Testing Configuration...")
    try:
        from src.config import Config
        config = Config()
        
        # Check required settings
        assert config.CHUNK_SIZE > 0
        assert config.CHUNK_OVERLAP >= 0
        assert config.TOP_K_CHUNKS > 0
        assert config.SIMILARITY_THRESHOLD >= 0
        assert config.OPENAI_API_KEY is not None
        
        print(f" Configuration valid")
        print(f"   • OpenAI Model: {config.OPENAI_MODEL}")
        print(f"   • Embedding Model: {config.EMBEDDING_MODEL}")
        print(f"   • API Key: {'*' * 20}...{config.OPENAI_API_KEY[-4:]}")
        return True
    except Exception as e:
        print(f" Configuration error: {e}")
        return False

def test_full_pipeline():
    """Test the complete RAG pipeline."""
    print("\n Testing Complete RAG Pipeline...")
    try:
        from src.rag_system import RAGSystem
        
        # Initialize system
        print("   Initializing RAG system...")
        rag = RAGSystem()
        
        # Initialize components
        print("   Initializing components...")
        if not rag.initialize():
            print(" Failed to initialize RAG system")
            return False
        
        # Load and process documents
        print("   Loading and processing documents...")
        if not rag.load_and_process_documents():
            print(" Failed to load documents")
            return False
        
        # Test queries
        test_queries = [
            "How do I authenticate with the API?",
            "What are the rate limits?",
            "How do I access data endpoints?"
        ]
        
        print("   Testing queries...")
        for i, query in enumerate(test_queries, 1):
            print(f"   Query {i}: {query[:30]}...")
            response = rag.query(query)
            
            if not response or 'answer' not in response:
                print(f" Query {i} failed")
                return False
            
            # Check for source citations
            if not any('[' in response['answer'] and '.md]' in response['answer'] 
                      for chunk in response.get('sources', [])):
                print(f" Query {i} missing proper citations")
                return False
        
        print(" Complete pipeline test successful")
        return True
        
    except Exception as e:
        print(f" Pipeline test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_cli_interface():
    """Test CLI interface availability."""
    print("\n  Testing CLI Interface...")
    try:
        import subprocess
        
        # Test main.py help
        result = subprocess.run([sys.executable, "main.py", "--help"], 
                              capture_output=True, text=True, timeout=10)
        
        if result.returncode != 0:
            print(f" CLI help failed: {result.stderr}")
            return False
        
        if "RAG-based Q&A system" not in result.stdout:
            print(" CLI help output incorrect")
            return False
        
        print(" CLI interface working")
        return True
        
    except Exception as e:
        print(f" CLI test failed: {e}")
        return False

def main():
    """Run all validation tests."""
    print(" RAG System Validation")
    print("=" * 50)
    
    tests = [
        ("Imports", test_imports),
        ("Dependencies", test_dependencies), 
        ("Configuration", test_configuration),
        ("CLI Interface", test_cli_interface),
        ("Full Pipeline", test_full_pipeline)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed += 1
            else:
                print(f" {test_name} test failed")
        except Exception as e:
            print(f" {test_name} test error: {e}")
    
    print("\n" + "=" * 50)
    print(f" Test Results: {passed}/{total} passed ({passed/total*100:.1f}%)")
    
    if passed == total:
        print(" All tests passed! RAG system is fully operational.")
        print("\n System is ready for production use!")
        print("\n Quick Start:")
        print("   python main.py status      # Check system status")
        print("   python main.py initialize  # Process documents")
        print("   python main.py query       # Interactive Q&A")
        return True
    else:
        print(f" {total - passed} tests failed. Please check the errors above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)