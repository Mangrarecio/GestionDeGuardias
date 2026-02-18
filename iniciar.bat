@echo off
echo ========================================
echo Sistema de Gestion de Guardias
echo Distrito Sanitario Jaen/Jaen Sur
echo ========================================
echo.

echo Verificando Python...
python --version
if errorlevel 1 (
    echo ERROR: Python no esta instalado
    echo Por favor instale Python desde https://www.python.org/downloads/
    pause
    exit /b 1
)

echo.
echo Instalando dependencias...
pip install -r requirements.txt

echo.
echo ========================================
echo Iniciando aplicacion...
echo ========================================
echo.
echo La aplicacion se abrira en tu navegador
echo Si no se abre automaticamente, ve a: http://localhost:8501
echo.
echo Usuario: admin
echo Contraseña: admin123
echo.
echo Presiona Ctrl+C para detener la aplicacion
echo ========================================
echo.

streamlit run app.py

pause
