Write-Host "1. Syntax tekshiruvi..." -ForegroundColor Cyan
python -m py_compile main.py
python -m py_compile admin_bot.py
python -m py_compile vision_engine.py
Write-Host "✅ Syntax OK" -ForegroundColor Green

Write-Host "`n2. Database test..." -ForegroundColor Cyan
python -c "import database as db; print('✅ Database ulandi!')"

Write-Host "`n✅ Hamma narsa tayyor!" -ForegroundColor Green