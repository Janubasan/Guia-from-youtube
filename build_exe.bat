@echo off
echo Instalando dependencias (pyinstaller e pyserial)...
pip install pyinstaller pyserial

echo.
echo Compilando script para comunicacao Ethernet...
pyinstaller --onefile printer_integration.py

echo.
echo Compilando script para comunicacao USB...
pyinstaller --onefile printer_integration_usb.py

echo.
echo ========================================================
echo Compilacao concluida!
echo Os arquivos .exe podem ser encontrados na pasta "dist".
echo ========================================================
pause
