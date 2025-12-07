import os
import re
from datetime import datetime
from uuid import uuid4
from typing import List

from qdrant_client.http.models import PointStruct
from qdrant_client.http.models import Distance, VectorParams

from services.embedding_service import embedding_service
from services.qdrant_service import qdrant_service, COLLECTION_NAME
from services.db_service import db_service
from models.models import TextbookContent # Assuming models.py is in backend/src/models

# Assuming the docs are in the project root's 'docs' directory
DOCS_DIR = os.path.join(os.getcwd(), 'docs') 
# Adjust if the Docusaurus docs directory is elsewhere, e.g., 'frontend/docs'

def chunk_text(text: str, max_tokens: int = 500, overlap: int = 50) -> List[str]:
    """Simple text chunking by paragraphs, then by sentences, with overlap."""
    chunks = []
    paragraphs = text.split('\n\n')
    
    current_chunk = ""
    for para in paragraphs:
        if not para.strip():
            continue
        
        # Estimate tokens (very rough, actual tokenizers are better)
        if len(current_chunk.split()) + len(para.split()) <= max_tokens:
            current_chunk += "\n\n" + para
        else:
            if current_chunk:
                chunks.append(current_chunk.strip())
            current_chunk = para
            
            # If a single paragraph is too long, try splitting by sentence
            if len(current_chunk.split()) > max_tokens:
                sentences = re.split(r'(?<=[.!?])\s+', current_chunk)
                sub_chunk = ""
                for sent in sentences:
                    if len(sub_chunk.split()) + len(sent.split()) <= max_tokens:
                        sub_chunk += " " + sent if sub_chunk else sent
                    else:
                        if sub_chunk:
                            chunks.append(sub_chunk.strip())
                        sub_chunk = sent
                if sub_chunk:
                    chunks.append(sub_chunk.strip())
                current_chunk = "" # Reset after handling long paragraph
    
    if current_chunk:
        chunks.append(current_chunk.strip())
        
    # Add overlap
    final_chunks = []
    for i, chunk in enumerate(chunks):
        if i > 0:
            previous_chunk_end = " ".join(chunks[i-1].split()[-overlap:])
            final_chunks.append(previous_chunk_end + " " + chunk)
        else:
            final_chunks.append(chunk)

    return [c for c in final_chunks if c.strip()]


def parse_docusaurus_markdown(docs_dir: str):
    """
    Parses Docusaurus markdown files to extract content and metadata.
    Generates TextbookContent objects.
    """
    content_objects: List[TextbookContent] = []
    
    for root, _, files in os.walk(docs_dir):
        for file_name in files:
            if file_name.endswith((".md", ".mdx")):
                file_path = os.path.join(root, file_name)
                
                # Derive chapter_id, section_id, source_url
                relative_path = os.path.relpath(file_path, docs_dir)
                parts = relative_path.split(os.sep)
                
                chapter_id = parts[0] if parts else "unknown"
                section_id = os.path.splitext(file_name)[0]
                source_url = f"/docs/{'/'.join(parts).replace('.mdx', '').replace('.md', '')}"
                
                with open(file_path, 'r', encoding='utf-8') as f:
                    full_content = f.read()
                
                # Simple header removal (e.g., Docusaurus frontmatter)
                content_start = 0
                if full_content.startswith('---'):
                    match = re.search(r'---\s*\n', full_content, re.DOTALL)
                    if match:
                        content_start = match.end()
                
                clean_content = full_content[content_start:].strip()
                
                chunks = chunk_text(clean_content)
                
                for chunk_text_content in chunks:
                    content_objects.append(TextbookContent(
                        id=uuid4(),
                        chapter_id=chapter_id,
                        section_id=section_id,
                        content_text=chunk_text_content,
                        embedding=[], # Will be populated later
                        source_url=source_url,
                        language="en" # Default, could be extracted from path or metadata
                    ))
    return content_objects

def ingest_data():
    print(f"Starting data ingestion from {DOCS_DIR}...")
    
    # 1. Parse Docusaurus Markdown files
    textbook_data = parse_docusaurus_markdown(DOCS_DIR)
    if not textbook_data:
        print("No textbook content found to ingest.")
        return

    # 2. Get embedding vector size from a sample
    sample_embedding = embedding_service.embed_text([textbook_data[0].content_text])[0]
    vector_size = len(sample_embedding)
    print(f"Detected embedding vector size: {vector_size}")

    # 3. Initialize Qdrant collection
    try:
        qdrant_service.recreate_collection(vector_size=vector_size)
        print(f"Qdrant collection '{COLLECTION_NAME}' recreated.")
    except Exception as e:
        print(f"Error recreating Qdrant collection: {e}")
        # Assuming Qdrant might not be running yet, try to proceed for now.
        # This will fail later if Qdrant isn't available.

    # 4. Process data in batches for embedding and upserting
    batch_size = 32 # Adjust based on embedding model and memory
    
    points_to_upsert: List[PointStruct] = []
    
    for i in range(0, len(textbook_data), batch_size):
        batch = textbook_data[i:i+batch_size]
        texts_batch = [item.content_text for item in batch]
        
        print(f"Embedding batch {i}-{i+len(batch)-1} of {len(textbook_data)}...")
        embeddings_batch = embedding_service.embed_text(texts_batch)
        
        for j, item in enumerate(batch):
            item.embedding = embeddings_batch[j]
            points_to_upsert.append(PointStruct(
                id=str(item.id),
                vector=item.embedding,
                payload=item.dict(exclude={'embedding'}) # Store metadata, exclude the large embedding list
            ))
            
            # Store metadata in PostgreSQL
            try:
                # Assuming 'id' is a primary key or unique identifier
                db_service.execute_query(
                    """
                    INSERT INTO textbook_content (id, chapter_id, section_id, content_text, source_url, language)
                    VALUES (%s, %s, %s, %s, %s, %s)
                    ON CONFLICT (id) DO UPDATE SET
                        chapter_id = EXCLUDED.chapter_id,
                        section_id = EXCLUDED.section_id,
                        content_text = EXCLUDED.content_text,
                        source_url = EXCLUDED.source_url,
                        language = EXCLUDED.language;
                    """,
                    (str(item.id), item.chapter_id, item.section_id, item.content_text, item.source_url, item.language)
                )
            except Exception as e:
                print(f"Error ingesting into PostgreSQL for ID {item.id}: {e}")
                # Continue processing other items, but log the error

    if points_to_upsert:
        print(f"Upserting {len(points_to_upsert)} points into Qdrant...")
        try:
            qdrant_service.upsert_points(points_to_upsert)
            print("Qdrant upsert complete.")
        except Exception as e:
            print(f"Error upserting into Qdrant: {e}")
    else:
        print("No points to upsert into Qdrant.")
            
    print("Data ingestion complete.")

if __name__ == "__main__":
    # Ensure database table exists before ingestion
    print("Ensuring PostgreSQL table 'textbook_content' exists...")
    try:
        db_service.execute_query(
            """
            CREATE TABLE IF NOT EXISTS textbook_content (
                id UUID PRIMARY KEY,
                chapter_id VARCHAR(255),
                section_id VARCHAR(255),
                content_text TEXT,
                source_url VARCHAR(255),
                language VARCHAR(10),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
            """
        )
        print("Table 'textbook_content' check/creation complete.")
    except Exception as e:
        print(f"Error ensuring PostgreSQL table exists: {e}")
        print("Please ensure your PostgreSQL database is running and accessible.")

ingest_data()
db_service.close_connection()
