# Quickstart Guide: Book Embeddings Ingestion Pipeline

## Setup

1. **Create the backend directory and initialize UV project:**
   ```bash
   mkdir backend
   cd backend
   uv init
   ```

2. **Install required dependencies:**
   ```bash
   uv add cohere qdrant-client httpx beautifulsoup4 lxml pydantic rich loguru python-dotenv
   ```

3. **Create environment file:**
   ```bash
   # Create .env file with required API keys
   touch .env
   ```

4. **Add environment variables to `.env`:**
   ```env
   COHERE_API_KEY=your_cohere_api_key_here
   QDRANT_URL=your_qdrant_url_here
   QDRANT_API_KEY=your_qdrant_api_key_here
   ```

## Usage

1. **Run the ingestion pipeline:**
   ```bash
   # From the backend directory
   python main.py --url https://example-docusaurus-site.com --collection my-docs
   ```

2. **Alternative with additional options:**
   ```bash
   python main.py --url https://example-docusaurus-site.com \
                  --collection my-docs \
                  --chunk-size 512 \
                  --chunk-overlap 64 \
                  --batch-size 10
   ```

## Environment Variables

- `COHERE_API_KEY`: Your Cohere API key for embedding generation
- `QDRANT_URL`: URL of your Qdrant instance (e.g., https://your-cluster.europe-west3-0.cloud.qdrant.io:6333)
- `QDRANT_API_KEY`: API key for Qdrant authentication

## Command Line Options

- `--url`: Base URL of the Docusaurus site to process (required)
- `--collection`: Name of the Qdrant collection to use (default: "docusaurus_docs")
- `--chunk-size`: Size of text chunks in tokens (default: 512)
- `--chunk-overlap`: Overlap between chunks in tokens (default: 64)
- `--batch-size`: Number of chunks to process in each embedding batch (default: 10)
- `--dry-run`: Run the process without storing embeddings (default: false)

## Expected Output

The pipeline will:
1. Discover URLs from sitemap.xml or fallback crawling
2. Extract and clean text content from each page
3. Chunk the content into appropriately sized segments
4. Generate embeddings using Cohere
5. Store embeddings in Qdrant with metadata
6. Perform a basic smoke-check search to verify functionality
7. Print a summary of the ingestion process

## Troubleshooting

- **URL discovery fails**: Ensure the site has a valid sitemap.xml or is crawlable
- **API errors**: Verify your API keys are correct and have sufficient quota
- **Memory issues**: Reduce batch size if processing large sites
- **Content extraction issues**: Check if the Docusaurus site structure is standard