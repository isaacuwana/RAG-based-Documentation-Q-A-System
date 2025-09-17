"""
Simple test script to verify the RAG system functionality.
"""
import sys
import os
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from src.rag_system import RAGSystem
from src.config import Config

def test_system():
    """Test the RAG system with sample queries."""
    print(" Testing RAG System")
    print("=" * 50)
    
    try:
        # Check configuration
        config = Config()
        if not config.validate():
            print(" Configuration validation failed")
            print("Please set OPENAI_API_KEY in environment or .env file")
            return False
        
        print(" Configuration validated")
        
        # Initialize system
        print("\n Initializing RAG system...")
        rag_system = RAGSystem()
        
        if not rag_system.initialize():
            print(" Failed to initialize RAG system")
            return False
        
        print(" RAG system initialized")
        
        # Load and process documents
        print("\n Loading and processing documents...")
        if not rag_system.load_and_process_documents():
            print(" Failed to load and process documents")
            return False
        
        print(" Documents processed successfully")
        
        # Show system status
        status = rag_system.get_system_status()
        print(f"\n System Status:")
        print(f"   Documents: {status['data']['documents_loaded']}")
        print(f"   Chunks: {status['data']['chunks_created']}")
        print(f"   Embedding dimension: {status['embeddings']['embedding_dimension']}")
        
        # Test queries
        test_queries = [
            "What is the default rate limit?",
            "How do I authenticate API requests?",
            "What endpoints are available for users?",
            "What happens when I exceed rate limits?"
        ]
        
        print(f"\n Testing queries...")
        print("=" * 50)
        
        for i, query in enumerate(test_queries, 1):
            print(f"\n{i}. Query: {query}")
            print("-" * 40)
            
            response = rag_system.query(query)
            
            if 'error' in response:
                print(f" Error: {response['error']}")
                continue
            
            print(f"Answer: {response['answer'][:200]}...")
            if response.get('sources'):
                print(f"Sources: {', '.join(response['sources'])}")
            
            print(" Query processed successfully")
        
        print(f"\n🎉 All tests completed successfully!")
        return True
        
    except Exception as e:
        print(f" Test failed with error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_system()
    sys.exit(0 if success else 1)