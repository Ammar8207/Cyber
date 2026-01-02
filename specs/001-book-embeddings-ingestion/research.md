# Research Document: Book Embeddings Ingestion Pipeline

## Decision: Python Project Structure
**Rationale**: Following user requirements to create a `backend/` directory and initialize a UV project with specified dependencies. UV is the next-generation Python package manager that provides fast dependency resolution.
**Alternatives considered**: Using pip/poetry instead of UV, or structuring as a multi-file project instead of single-file implementation.

## Decision: Dependency Selection
**Rationale**:
- `cohere`: For generating text embeddings as specified in requirements
- `qdrant-client`: For interacting with Qdrant vector database
- `httpx`: For efficient async HTTP requests during URL discovery and content fetching
- `beautifulsoup4` + `lxml`: For parsing HTML content from Docusaurus sites
- `pydantic`: For data validation and structured models
- `rich` + `loguru`: For enhanced logging and user interface during processing
**Alternatives considered**: Using requests instead of httpx, lxml alone for parsing, or different logging solutions.

## Decision: URL Discovery Method
**Rationale**: Prioritizing sitemap.xml discovery over fallback crawling aligns with best practices for respecting website structures and avoiding overloading servers. Sitemaps provide an authoritative list of public URLs.
**Alternatives considered**: Direct crawling from a seed URL, using robots.txt for guidance, or third-party crawling services.

## Decision: Text Chunking Strategy
**Rationale**: Using stable IDs for chunks enables deduplication and idempotent processing during repeated runs. Overlap between chunks helps preserve context across chunk boundaries for better semantic search results.
**Alternatives considered**: Random chunk IDs, no overlap between chunks, or semantic-aware chunking.

## Decision: Batch Embedding Process
**Rationale**: Batching embeddings improves efficiency and respects API rate limits while optimizing for cost and performance. Cohere APIs typically support batch processing.
**Alternatives considered**: Processing one document at a time, or custom queue-based processing.

## Decision: Qdrant Collection Management
**Rationale**: Creating collections dynamically if missing provides a better user experience by reducing setup overhead while maintaining data integrity.
**Alternatives considered**: Requiring pre-created collections, or using default collection always.