#!/usr/bin/env python3
"""
Demo script showing RAG system functionality without requiring OpenAI API key.
This demonstrates the complete pipeline except for the final LLM response generation.
"""
import sys
import os
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from src.config import Config
from src.document_loader import DocumentLoader
from src.text_processor import TextProcessor
from src.embeddings import EmbeddingManager

def demo_rag_pipeline():
    """Demonstrate the complete RAG pipeline."""
    print(" RAG System Demo - Complete Pipeline")
    print("=" * 60)
    
    # Initialize configuration
    config = Config()
    print(f" Configuration loaded:")
    print(f"   • Chunk size: {config.CHUNK_SIZE}")
    print(f"   • Chunk overlap: {config.CHUNK_OVERLAP}")
    print(f"   • Top-K chunks: {config.TOP_K_CHUNKS}")
    print(f"   • Similarity threshold: {config.SIMILARITY_THRESHOLD}")
    print(f"   • Embedding model: {config.EMBEDDING_MODEL}")
    
    # Load documents
    print(f"\n Loading documents from '{config.DOCUMENTS_PATH}'...")
    loader = DocumentLoader(config.DOCUMENTS_PATH)
    documents = loader.load_documents()
    print(f" Loaded {len(documents)} documents:")
    for doc in documents:
        print(f"   • {doc.filename} ({len(doc.content)} chars)")
    
    # Process into chunks
    print(f"\n  Processing documents into chunks...")
    processor = TextProcessor(
        chunk_size=config.CHUNK_SIZE,
        chunk_overlap=config.CHUNK_OVERLAP
    )
    chunks = processor.process_documents(documents)
    print(f" Created {len(chunks)} chunks")
    
    # Create embeddings
    print(f"\n Creating embeddings with {config.EMBEDDING_MODEL}...")
    embedding_manager = EmbeddingManager(model_name=config.EMBEDDING_MODEL)
    embeddings = embedding_manager.create_embeddings(chunks)
    print(f" Generated embeddings: {embeddings.shape}")
    
    # Demo queries
    demo_queries = [
        "How do I authenticate with the API?",
        "What are the rate limits?",
        "How do I access data endpoints?",
        "What happens when I exceed rate limits?"
    ]
    
    print(f"\n Testing similarity search with demo queries...")
    print("=" * 60)
    
    for i, query in enumerate(demo_queries, 1):
        print(f"\n Query {i}: '{query}'")
        
        # Find similar chunks
        results = embedding_manager.find_similar_chunks(
            query, 
            top_k=config.TOP_K_CHUNKS,
            threshold=config.SIMILARITY_THRESHOLD
        )
        
        if results:
            print(f" Found {len(results)} relevant chunks:")
            for j, result in enumerate(results, 1):
                chunk = result['chunk']
                score = result['similarity']
                print(f"   {j}. [{chunk.source_document}] (Score: {score:.3f})")
                print(f"      Preview: {chunk.content[:120]}...")
                
            # Simulate what would be sent to LLM
            print(f"\n Context that would be sent to LLM:")
            context_parts = []
            for result in results:
                chunk = result['chunk']
                context_parts.append(f"Source: {chunk.source_document}\nContent: {chunk.content}")
            
            context = "\n\n---\n\n".join(context_parts)
            print(f"   Context length: {len(context)} characters")
            print(f"   Sources: {', '.join(set(r['chunk'].source_document for r in results))}")
            
            # Show what the prompt would look like
            prompt = f"""Based on the following context from technical documentation, answer the user's question. Always cite sources using the format [filename.md].

Context:
{context[:300]}...

Question: {query}

Answer:"""
            
            print(f"\n LLM Prompt preview (first 300 chars of context):")
            print(f"   Prompt length: {len(prompt)} characters")
            print(f"   Would include citations: {[r['chunk'].source_document for r in results]}")
            
        else:
            print(" No relevant chunks found above threshold")
    
    # Show system statistics
    print(f"\n System Statistics:")
    stats = embedding_manager.get_embedding_stats()
    for key, value in stats.items():
        print(f"   • {key}: {value}")
    
    print(f"\n" + "=" * 60)
    print(" RAG Pipeline Demo Complete!")
    print("\n What this demonstrates:")
    print("   • Document loading and preprocessing")
    print("   • Intelligent text chunking") 
    print("   • Semantic embedding generation")
    print("   • Similarity-based retrieval")
    print("   • Context preparation for LLM")
    print("   • Source citation tracking")
    print("\n To enable full Q&A functionality:")
    print("   1. Add OpenAI API key to .env file")
    print("   2. Run: python main.py initialize")
    print("   3. Run: python main.py query")
    
    return True

if __name__ == "__main__":
    try:
        demo_rag_pipeline()
    except Exception as e:
        print(f" Demo failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)