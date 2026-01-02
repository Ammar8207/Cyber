# Data Model: Book Embeddings Ingestion Pipeline

## Document Chunk
Represents a segment of text content extracted from a Docusaurus page

**Fields:**
- `id` (str): Stable identifier for the chunk (likely generated from source URL + position)
- `content` (str): The actual text content of the chunk
- `source_url` (str): Original URL from which the content was extracted
- `section` (str): Section/heading context from the source document
- `position` (int): Position of this chunk within the original document
- `metadata` (dict): Additional metadata about the chunk
- `embedding` (list[float]): Vector embedding representation of the content

**Validation:**
- Content must not be empty
- Source URL must be a valid URL
- Embedding must have consistent dimensions (as per Cohere model)

## Crawl Result
Collection of extracted content from a Docusaurus site

**Fields:**
- `id` (str): Unique identifier for this crawl session
- `source_url` (str): Base URL of the Docusaurus site crawled
- `discovered_urls` (list[str]): List of URLs discovered during crawling
- `processed_chunks` (list[DocumentChunk]): List of document chunks extracted
- `status` (str): Processing status (e.g., 'completed', 'failed', 'partial')
- `created_at` (datetime): Timestamp when crawl was initiated
- `stats` (dict): Statistics about the crawl (pages processed, errors, etc.)

## Embedding Vector
Numerical representation of text content stored in a vector database

**Fields:**
- `id` (str): Unique identifier for the vector (corresponds to Document Chunk ID)
- `vector` (list[float]): The actual embedding vector (n-dimensional)
- `payload` (dict): Metadata payload including source_url, section, content, etc.
- `collection_name` (str): Name of the Qdrant collection where it's stored

**Validation:**
- Vector must have consistent dimensions
- ID must be unique within the collection
- Payload must contain required metadata fields

## Configuration Model
Configuration parameters for the ingestion pipeline

**Fields:**
- `base_url` (str): Base URL of the Docusaurus site to process
- `chunk_size` (int): Size of text chunks in characters/tokens
- `chunk_overlap` (int): Overlap between chunks in characters/tokens
- `batch_size` (int): Number of chunks to process in each embedding batch
- `qdrant_url` (str): URL of the Qdrant instance
- `qdrant_api_key` (str): API key for Qdrant authentication
- `cohere_api_key` (str): API key for Cohere authentication
- `collection_name` (str): Name of the Qdrant collection to use

**Validation:**
- URLs must be valid
- API keys must be provided
- Collection name must follow Qdrant naming conventions
- Chunk size and overlap must be positive integers