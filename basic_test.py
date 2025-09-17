"""
Basic test script to verify core functionality without heavy dependencies.
"""
import sys
import os
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

def test_imports():
    """Test basic imports."""
    print(" Testing Basic Imports...")
    
    try:
        from src.config import Config
        print(" Config import successful")
    except Exception as e:
        print(f" Config import failed: {e}")
        return False
    
    try:
        from src.document_loader import DocumentLoader
        print(" DocumentLoader import successful")
    except Exception as e:
        print(f" DocumentLoader import failed: {e}")
        return False
    
    try:
        from src.text_processor import TextProcessor
        print(" TextProcessor import successful")
    except Exception as e:
        print(f" TextProcessor import failed: {e}")
        return False
    
    return True

def test_config():
    """Test configuration system."""
    print("\n  Testing Configuration...")
    
    try:
        from src.config import Config
        config = Config()
        
        # Test basic attributes
        assert hasattr(config, 'CHUNK_SIZE')
        assert hasattr(config, 'CHUNK_OVERLAP')
        assert hasattr(config, 'TOP_K_CHUNKS')
        
        print(f" Chunk size: {config.CHUNK_SIZE}")
        print(f" Chunk overlap: {config.CHUNK_OVERLAP}")
        print(f" Top-K chunks: {config.TOP_K_CHUNKS}")
        
        return True
    except Exception as e:
        print(f" Configuration test failed: {e}")
        return False

def test_document_loading():
    """Test document loading."""
    print("\n Testing Document Loading...")
    
    try:
        from src.document_loader import DocumentLoader
        
        # Test with documents directory
        docs_path = "documents"
        if not Path(docs_path).exists():
            print(f" Documents directory not found: {docs_path}")
            return False
        
        loader = DocumentLoader(docs_path)
        documents = loader.load_documents()
        
        if not documents:
            print(" No documents loaded")
            return False
        
        print(f" Loaded {len(documents)} documents")
        
        # Test document stats
        stats = loader.get_document_stats(documents)
        print(f" Total characters: {stats['total_characters']:,}")
        print(f" Average length: {stats['average_length']:,}")
        
        return True
    except Exception as e:
        print(f" Document loading test failed: {e}")
        return False

def test_text_processing():
    """Test text processing."""
    print("\n  Testing Text Processing...")
    
    try:
        from src.document_loader import DocumentLoader
        from src.text_processor import TextProcessor
        
        # Load documents first
        loader = DocumentLoader("documents")
        documents = loader.load_documents()
        
        if not documents:
            print(" No documents to process")
            return False
        
        # Process documents
        processor = TextProcessor(chunk_size=500, chunk_overlap=50)
        chunks = processor.process_documents(documents)
        
        if not chunks:
            print(" No chunks created")
            return False
        
        print(f" Created {len(chunks)} chunks")
        
        # Test chunk stats
        stats = processor.get_chunk_stats(chunks)
        print(f" Average chunk length: {stats['average_length']}")
        print(f" Min chunk length: {stats['min_length']}")
        print(f" Max chunk length: {stats['max_length']}")
        
        # Show sample chunk
        if chunks:
            sample_chunk = chunks[0]
            print(f" Sample chunk from: {sample_chunk.source_document}")
            print(f"   Content preview: {sample_chunk.content[:100]}...")
        
        return True
    except Exception as e:
        print(f" Text processing test failed: {e}")
        return False

def test_cli_structure():
    """Test CLI structure."""
    print("\n  Testing CLI Structure...")
    
    try:
        # Check if main.py exists and has basic structure
        main_file = Path("main.py")
        if not main_file.exists():
            print(" main.py not found")
            return False
        
        with open(main_file, "r", encoding="utf-8") as f:
            content = f.read()
        
        required_elements = ["@click.group()", "def query(", "def status("]
        missing = []
        
        for element in required_elements:
            if element not in content:
                missing.append(element)
        
        if missing:
            print(f" Missing CLI elements: {missing}")
            return False
        
        print(" CLI structure looks good")
        return True
    except Exception as e:
        print(f" CLI structure test failed: {e}")
        return False

def main():
    """Run all basic tests."""
    print(" Basic RAG System Tests")
    print("=" * 50)
    
    tests = [
        ("Basic Imports", test_imports),
        ("Configuration", test_config),
        ("Document Loading", test_document_loading),
        ("Text Processing", test_text_processing),
        ("CLI Structure", test_cli_structure)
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
        print(" All basic tests passed!")
        print("\nNext steps:")
        print("1. Wait for sentence-transformers installation to complete")
        print("2. Install remaining dependencies: python -m pip install openai tqdm")
        print("3. Set up your OpenAI API key in .env file")
        print("4. Run: python main.py status")
    else:
        print(" Some tests failed. Please check the errors above.")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)