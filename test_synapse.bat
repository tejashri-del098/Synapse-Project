@echo off
echo ========================================
echo    SYNAPSE APP - COMPLETE TEST SUITE
echo ========================================
echo.

echo [1/5] Testing Backend Health...
curl -s http://localhost:8000 && echo. && echo ✓ Backend is healthy || echo ✗ Backend is down
echo.

echo [2/5] Adding Test Items...
curl -X POST http://localhost:8000/add_item -H "Content-Type: application/json" -d "{\"title\":\"Test Article\",\"content\":\"This is a test article about artificial intelligence and machine learning.\",\"category\":\"Technology\",\"type\":\"Article\"}" && echo.
timeout /t 1 >nul
curl -X POST http://localhost:8000/add_item -H "Content-Type: application/json" -d "{\"title\":\"Product Idea\",\"content\":\"An innovative app for managing knowledge.\",\"category\":\"Business\",\"type\":\"Idea\"}" && echo.
echo ✓ Test items added
echo.

echo [3/5] Fetching All Items...
curl -s http://localhost:8000/get_items | python -m json.tool > test_items.json
echo ✓ Items saved to test_items.json
echo.

echo [4/5] Testing Weekly Summary...
curl -s http://localhost:8000/weekly_summary | python -m json.tool
echo.

echo [5/5] Testing Frontend...
curl -s http://localhost:5173 > nul && echo ✓ Frontend is running || echo ✗ Frontend is down
echo.

echo ========================================
echo    TEST COMPLETE!
echo ========================================
echo.
echo Next Steps:
echo - Open http://localhost:5173 in your browser
echo - Check test_items.json for API response
echo.
pause
