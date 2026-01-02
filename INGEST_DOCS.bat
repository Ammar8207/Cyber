@echo off
echo ========================================
echo Ingesting Documentation into Qdrant
echo ========================================
echo.
echo This will crawl your Docusaurus site and create embeddings.
echo Due to API rate limits, this may take several minutes.
echo.
echo Press Ctrl+C to cancel, or
pause

cd /d "%~dp0backend"

echo.
echo Starting ingestion with small batches to avoid rate limits...
echo.

python main.py --url "https://cyberattacks-in-history.vercel.app/docs" --batch-size 1

if errorlevel 1 (
    echo.
    echo ========================================
    echo Ingestion FAILED
    echo ========================================
    echo.
    echo This is likely due to Cohere API rate limits.
    echo Wait 2-3 minutes and run this script again.
    echo.
) else (
    echo.
    echo ========================================
    echo Ingestion SUCCESSFUL!
    echo ========================================
    echo.
    echo Your documentation has been embedded and stored in Qdrant.
    echo You can now use the chat bot at http://localhost:3000/chat
    echo.
)

pause
