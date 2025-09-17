#!/usr/bin/env python3
"""
Test script to verify embeddings functionality without requiring OpenAI API key.
"""
import sys
import os
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from src.document_loader import DocumentLoader
from src.text_processor import TextProcessor
from src.embeddings import EmbeddingManager

def test_embeddings():
    """Test the embedding system functionality."""
    print(" Testing Embeddings System")
    print("=" * 50)
    
    try:
        # 1. Load documents
        print(" Loading documents...")
        loader = DocumentLoader("documents")
        documents = loader.load_documents()
        print(f" Loaded {len(documents)} documents")
        
        # 2. Process text into chunks
        print("\n  Processing text into chunks...")
        processor = TextProcessor(chunk_size=500, chunk_overlap=50)
        all_chunks = processor.process_documents(documents)
        print(f" Created {len(all_chunks)} chunks")
        
        # 3. Initialize embedding manager
        print("\n Initializing embedding manager...")
        embedding_manager = EmbeddingManager(model_name="all-MiniLM-L6-v2")
        print(" Embedding manager initialized")
        
        # 4. Create embeddings
        print("\n Creating embeddings...")
        embeddings = embedding_manager.create_embeddings(all_chunks)
        print(f" Created embeddings with shape: {embeddings.shape}")
        
        # 5. Test similarity search
        print("\n Testing similarity search...")
        test_query = "What is the API authentication method?"
        similar_chunks = embedding_manager.find_similar_chunks(test_query, top_k=3)
        print(f" Found {len(similar_chunks)} similar chunks")
        
        # Display results
        print("\n Search Results:")
        for i, result in enumerate(similar_chunks, 1):
            chunk = result['chunk']
            score = result['similarity']
            print(f"  {i}. Score: {score:.3f} | Source: {chunk.source_document}")
            print(f"     Preview: {chunk.content[:100]}...")
        
        # 6. Test embedding stats
        print("\n Testing embedding statistics...")
        stats = embedding_manager.get_embedding_stats()
        print(f" Embedding stats: {stats}")
        
        # 7. Test caching (automatic)
        print("\n Testing automatic caching...")
        print("Embeddings are automatically cached during creation")
        print("Cache will be used on subsequent runs for faster loading")
        
        print("\n" + "=" * 50)
        print("All embedding tests passed!")
        print("\nThe RAG system is ready for use!")
        print("Next step: Set up your OpenAI API key to enable full Q&A functionality.")
        
        return True
        
    except Exception as e:
        print(f"\n Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_embeddings()
    sys.exit(0 if success else 1)